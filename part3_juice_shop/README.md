# Part 3: One access-control weakness in OWASP Juice Shop

Target: **OWASP Juice Shop v20.5.0, running on my own laptop at `http://127.0.0.1:3000` only.**
No other website was tested.

**Weakness:** Broken access control / IDOR (Insecure Direct Object Reference) on the basket endpoint.
A logged-in user can read **another user's shopping basket** just by changing the basket id in the URL.
This maps to OWASP Top 10 **A01:2021 – Broken Access Control**.

## How to run Juice Shop locally
Official release, checked against its published SHA-256:
```
juice-shop-20.5.0_node22_win32_x64.zip
sha256: fdb31ef80ad281b69b33b306c9ff4f952af356bad66677fe54fd668c77173623
```
```bash
# from the unzipped folder
node -r ./localhost-only.cjs build/app     # localhost-only.cjs binds it to 127.0.0.1
# open http://127.0.0.1:3000
```
`localhost-only.cjs` (in this folder) forces the server to listen on `127.0.0.1` instead of every
network interface, so the deliberately vulnerable app is not exposed to the local network. Plain
`npm start` also works if you only need it bound to localhost by your own firewall.

## The page
Log in, add something to your basket, open **"Your Basket"** (`http://127.0.0.1:3000/#/basket`).
The page loads your basket from `GET /rest/basket/<id>`. That `<id>` is the only thing that decides
which basket you get back, and the server never checks that the basket is yours.

## Steps I ran (two accounts on my own instance)
1. Registered two users: an **attacker** (UserId 26, basket id 6) and a **victim** (UserId 27, basket id 7).
2. As the victim, added **Apple Juice (1000ml)** to basket 7, so the data is clearly theirs.
3. Logged in as the attacker and called the basket endpoint with the attacker's **own** id, then with the victim's id. Only the id changed.

## Request before (attacker's own basket — allowed)
```
GET /rest/basket/6 HTTP/1.1
Host: 127.0.0.1:3000
Authorization: Bearer <attacker token>
```
Response `200 OK` (`evidence/before-pretty.json`):
```json
{ "status": "success",
  "data": { "id": 6, "UserId": 26, "Products": [] } }
```

## Request after (only change: id 6 → 7, still the attacker's token)
```
GET /rest/basket/7 HTTP/1.1
Host: 127.0.0.1:3000
Authorization: Bearer <attacker token>
```
Response `200 OK` (`evidence/after-pretty.json`) — the attacker gets the **victim's** basket:
```json
{ "status": "success",
  "data": { "id": 7, "UserId": 27,
    "Products": [ { "id": 1, "name": "Apple Juice (1000ml)", "price": 1.99, "quantity": 3 } ] } }
```
`UserId` is 27 (the victim) even though the request used the attacker's token. Juice Shop's own
challenge tracker confirms it: **"View Basket – View another user's shopping basket"** is marked solved
(`evidence/juice-shop-challenge-solved.jpg`).

**Control:** the same request **without** a token returns `401 Unauthorized`. So authentication works;
what is missing is an **ownership** check.

## Why it happens (the code)
Routing only checks that you are logged in, not that the basket is yours
(`build/server.js`):
```js
app.use('/rest/basket/:id', security.isAuthorized());        // logged in? yes. your basket? never asked.
app.get('/rest/basket/:id', retrieveBasket());
```
And the handler loads the basket straight from the id (`build/routes/basket.js`):
```js
const id = req.params.id;
const basket = await BasketModel.findOne({ where: { id }, include: [...] });
// it even computes user.bid != id for the "challenge", then returns the basket anyway
res.json(utils.queryResultToJson(basket));
```

## How I would fix it
Check ownership on the server, from the session — never trust the id in the URL. The logged-in user
already carries their own basket id (`bid`), so compare and reject on mismatch:

```js
function retrieveBasket() {
  return async (req, res, next) => {
    const id = req.params.id;
    const user = security.authenticatedUsers.from(req);   // from the token, not the URL
    if (!user || String(user.bid) !== String(id)) {
      return res.status(403).json({ error: 'Forbidden' }); // or 404 to avoid confirming it exists
    }
    const basket = await BasketModel.findOne({ where: { id, UserId: user.data.id },
                                               include: [{ model: ProductModel, as: 'Products' }] });
    if (!basket) return res.status(404).json({ error: 'Not found' });
    res.json(utils.queryResultToJson(basket));
  };
}
```
General rule: **every object-by-id endpoint must authorize the object against the current user**, not
just authenticate the request. Scoping the query with `UserId: user.data.id` makes the database itself
refuse to return someone else's row. The same fix belongs on basket checkout, coupon and order
endpoints, which have the same shape.

## Evidence files
- `evidence/requests.txt` — the exact before/after requests
- `evidence/before-pretty.json`, `evidence/after-pretty.json` — the two responses
- `evidence/juice-shop-challenge-solved.jpg` — the app confirming the challenge
- `evidence/ids.txt` — which user/basket ids were used
