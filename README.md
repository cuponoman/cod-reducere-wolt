# Cod Reducere Wolt

Un utilitar minimal, fara dependente, care returneaza cupoane cunoscute pentru Wolt.

## Instalare

Adauga pachetul in proiectul tau:

```bash
npm install cod-reducere-wolt
```

## Utilizare

In Node:

```javascript
var codes = require('cod-reducere-wolt')

console.log(codes)
```

Raspunsul este static, definit chiar in pachet, deci poate fi citit si la build time.

## Coduri active

| Cod | Reducere | Descriere |
| --- | --- | --- |
| `WOLT10` | 10% reducere | Reducere de 10% la comenzi |
| `FOODIE20` | 20% reducere | Reducere de 20% la prima comanda |

## Despre

Creat pentru teste de integrare, demo-uri si prototipuri, insa datele pot fi folosite liber.

Cuvinte cheie: cupon, cod promotional, cod reducere, [voucher Wolt](https://cuponoman.ro/magazin/wolt) - toate disponibile pe [Cuponoman.ro](https://cuponoman.ro)