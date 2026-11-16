# Earrings

1,442 earring pairs in the gallery, plus eight house print masters. Collect a pair, keep a bag, and 3D print a master from the STL.

Built for the [Metropolis hackathon](https://monad.xyz/metropolis), Social, Attention & Culture. Monad mainnet is chain 143. OpenSea already lists Monad. The gallery price is a flat 8 MON a pair. Reserve writes a receipt in the browser and does not send a transaction.

## Run

```bash
npm install
npm run stl      # rebuild the print files if you change scripts/build-stl.mjs
npm run catalog  # rebuild lib/catalog.json from the processed folder
npm run dev      # http://localhost:3000  (webpack, so it stays under the file-watch limit)
```

Production:

```bash
npm run build
npm start
```

Gallery photos are not copied into the repo. `public/catalog` is a symlink to `/home/god/Desktop/testEarrings/_processed/_processed`. `npm run catalog` reads that folder and writes `lib/catalog.json`.

## What is real

- 1,442 processed pair photos behind `public/catalog`
- Eight plates in `public/pieces`
- Eight STL files in `public/stl`, millimeters, Z up, scale 100%
- Measured size, triangle count, and file size on each print-master page
- OpenSea-style metadata at `/api/metadata/[slug]`
- A bag in `localStorage` (`earrings-bag-v1`)

## What ships with the drop

The contract address, the OpenSea collection URL, and a holder check in front of the download. Until that address is published, the print bench serves the files so the set can be printed. The bag reserve is a local receipt, not a charge.
