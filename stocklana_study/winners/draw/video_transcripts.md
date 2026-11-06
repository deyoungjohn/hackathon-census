# Video Transcripts — Draw

All videos were retrieved/liveness-checked on 2026-10-23. Timestamps are from platform captions.

## Pitch Video: Draw Pitch Video

- URL: https://youtu.be/Gjp529PUYIo
- Channel: Serenity
- Uploaded: 2026-09-16T01:34:20-07:00
- Duration: 2:54 (174s)
- Transcript: auto-generated captions (English)

**Description (verbatim):**

```
This is the Idea behind Draw, Me solving my own personal problem. And how well I solved it.
```


### Transcript

[00:00] Wealthy investors don't usually sell
[00:01] their shares when they need cash.
[00:03] Instead, they don't borrow against them.
[00:05] This is not some crazy financial trick.
[00:07] It's a simple product called security
[00:09] backed lending. But usually, you're
[00:11] dealing with a private bank, a pretty
[00:13] high minimum, and a process that can
[00:15] take days. Most people don't have this
[00:17] option, so they just sell their shares.
[00:19] And I've done it. Sold my shares.
[00:21] Whenever I needed money quickly, I had
[00:22] two choices. Take the money now, or keep
[00:25] the investment I've been building. I
[00:27] took the money. I sold shares in a
[00:28] company I believed in. And the annoying
[00:31] part is I was right about the company. I
[00:33] just couldn't afford to wait. I was
[00:34] right, but I sold anyway. Now, this same
[00:37] kind of shares exists on chain. For
[00:39] example, in XSTOCK, which makes it
[00:41] possible for me to now sell in a couple
[00:42] of seconds. But that's not really the
[00:44] problem I had. It just makes the selling
[00:46] part faster. It's not really making it
[00:48] easier for me to sell something I want
[00:49] to keep. I want to be able to use what I
[00:51] own without having to get rid of it. And
[00:53] that means needing it in a brokerage
[00:55] account. For someone without one, it's
[00:57] worse. If you don't have access to a
[00:58] normal credit, owning something valuable
[01:01] doesn't necessarily help you when you
[01:02] need cash.
[01:04] You can have assets sitting there, but
[01:05] the only way you get the money out is by
[01:07] selling it, which means you don't own
[01:08] [music] it anymore. And that's what
[01:10] Dropp is for. You got to pay for
[01:12] something. Instead of selling your
[01:13] shares, Dropp borrows against them. The
[01:15] shares are the collaterals. The nice
[01:17] thing about doing this with tokenized
[01:18] assets is that the collateral is already
[01:20] on chain. The lending infrastructure is
[01:22] already there, too. Camino, for example,
[01:24] lends against supported assets. But no
[01:26] one wants to think about their health
[01:27] factor, collateral ratio, that's where
[01:30] their position is getting close to the
[01:32] liquidation just because they want to
[01:34] buy something of $40. That's not a great
[01:36] payment experience, so Dropp takes that
[01:38] part away. Here's a normal shop. One
[01:41] button. I put up half a share of Nvidia
[01:43] as collateral. Before I confirm, I can
[01:45] see how much I'm borrowing, what I'm
[01:47] paying, and the price Nvidia would have
[01:49] to fall to before my position is at
[01:51] risk. I enter my PIN. And that's it. $40
[01:54] goes to the shop, and I still own my
[01:56] shares. The whole thing happens as one
[01:58] transaction. I put up the collateral,
[02:00] borrow the money, and pay the merchants.
[02:02] If any of these doesn't go through, the
[02:04] transaction doesn't happen. And this
[02:05] doesn't have to be a shop. I could draw
[02:07] the money straight to my own wallet. I
[02:09] could sell it to somebody else. And when
[02:10] I have the money, I pay back the loan
[02:12] and get my shares back. And this is
[02:13] where Solana makes sense. Tokenized
[02:15] stocks can be traded around the clock.
[02:17] So, a payment on Saturday night doesn't
[02:19] become weird because the lending and the
[02:21] payment can happen on chain. And because
[02:23] the transaction is atomic, you don't end
[02:25] up in an awkward middle state where
[02:27] you've borrowed the money, but the
[02:28] transaction has not gone through.
[02:30] This is also very easy, as merchants can
[02:32] integrate this into their website with
[02:33] just a few lines of JavaScript. And that
[02:35] is it. They don't need to know if the
[02:36] customer has a wallet. They don't need
[02:37] to know what the collateral is. They
[02:39] just get paid. I'm not a lending expert.
[02:41] I'm just the one who had to sell what I
[02:43] really wanted because I needed the money
[02:45] most at that time. Now, the protocol
[02:47] exists to do something different.
[02:49] So, I built Drop. Take the money, keep
[02:51] the share. That's Drop.

## Technical Video: Draw technical Video

- URL: https://youtu.be/F6_dbqS7Bbc
- Channel: Serenity
- Uploaded: 2026-09-25T00:46:00-07:00
- Duration: 8:15 (495s)
- Transcript: auto-generated captions (English)

**Description (verbatim):**

```
This is a technical think through video of why and how I built Draw || Solana
```


### Transcript

[00:00] Quickly, before I go into the code,
[00:01] there's one thing I need to explain
[00:03] because you wouldn't really see it from
[00:04] just reading the repo. Basically,
[00:06] everything in here treats a tokenized
[00:08] Nvidia share as it is a big Nvidia
[00:10] share, and it's not really it. It's a
[00:13] token backed by one, which usually
[00:15] tracks fine, but it doesn't always. And
[00:18] if it drifts, then the collateral value
[00:20] I'm working with is wrong. And so is the
[00:22] liquidation price I'm showing people,
[00:24] which is a bad one because it's the
[00:26] number they're actually making a
[00:27] decision on. So, my initial idea was to
[00:30] just compare two prices. Pyth has a feed
[00:32] for the token and a feed for the real
[00:33] stock. Subtract one from the other and
[00:36] done. Well, that doesn't work through.
[00:38] And it took me a while to figure out
[00:40] why. The stock feed stopped uploading
[00:41] when the market closes. So, on the
[00:43] weekend, they're comparing a live price
[00:45] against a frozen one. And the weekend is
[00:47] exactly when I care because that's the
[00:49] whole reason my LTV, that is
[00:51] loan-to-value for Draw, is low to begin
[00:53] with. So, instead, I use a feed Pyth
[00:55] publishes just the ratio, the token
[00:57] priced in the share. It runs all the
[00:58] time, weekends included. If it goes more
[01:01] than 2% off, then Draw won't lend
[01:03] against it. And it is just an account
[01:05] read on Solana, the same RPC I'm already
[01:07] using. Actually, their hosted API needs
[01:09] a Pyth feed now, but the chain stuff
[01:11] doesn't. Anyway, let's look at the code.
[01:13] The user sends a payment, but under the
[01:16] hood of this one transaction, it
[01:17] deposits tokenized stocks into Camino,
[01:20] then borrows USDC against it, and then
[01:22] pays a shop or transfers to a wallet
[01:25] address.
[01:26] All these have to be complete in this
[01:28] one transaction because if you split it,
[01:30] you might get to a moment where somebody
[01:33] owes money, but the funds has not yet
[01:35] reached the shop or a designated wallet.
[01:39] And with this, you'll then have to start
[01:40] writing, um, reconciliation code for the
[01:44] payment product, which is a a bad place
[01:47] to end up.
[01:48] So, the rule in Draw was simple. It's
[01:50] either it fits in one transaction or it
[01:53] doesn't ship at all. So, the transaction
[01:56] Each transaction is atomic and almost
[01:58] everything interesting during my build
[01:59] time came from this. Solana caps a
[02:03] transaction at 1232 bytes, but in making
[02:06] my transactions atomic, it came out as
[02:09] 1512 bytes. And this is because Camino
[02:11] deposits and borrows such a long list of
[02:14] account reserve, oracles, farm, votes.
[02:18] And yeah, the fix for that is a lookup
[02:20] table or an address lookup table, ALT.
[02:23] And yeah, Camino makes one for each user
[02:26] during setup. But the issue is on the
[02:28] first draw, the ALT is being created
[02:31] inside the same transaction, so the
[02:33] table is still empty and it compresses
[02:35] nothing at exactly the same moment that
[02:37] the transaction actually needs it. So,
[02:40] um to solve this, Draw has its own
[02:42] table. And yeah, the way it gets built
[02:44] is the part I'm most happy with.
[02:47] It builds the whole Draw twice for two
[02:50] random generated users, and it takes
[02:52] every account that both transaction
[02:54] touches and keep only the overlaps. So,
[02:57] this way anything specific to a person
[02:59] drops out on its own. That is their
[03:01] wallet, their token account, their
[03:03] obligations. Now, what's left is what
[03:06] every Draw has in common. So, that's the
[03:08] program, the market, the reserve,
[03:11] oracles, and um the mint. Because they
[03:14] are worked out rather than being typed
[03:16] by hand, the table works for people that
[03:20] or accounts that didn't exist when the
[03:23] ALT was created. Yeah, so 16
[03:26] instructions against the limit of 1026
[03:28] by 1232 bytes. That includes the
[03:31] one-time transaction setup riding along
[03:33] inside the same transaction as the
[03:35] payment. And this last line is the shop
[03:38] own server confirming that it got paid.
[03:41] Um the promise here to make the flow of
[03:44] Draw very easy is that even a wallet
[03:46] that's never had SOL can pay for
[03:48] something. So, no No fee, no seed
[03:51] phrase, nothing to top up. But then this
[03:54] is a challenge because the first draw
[03:56] transaction would fail at insufficient
[03:59] lamp zero, needs 1280640.
[04:04] Camino charges the users rent for their
[04:06] own obligation and their own lookup
[04:08] table, not the fee paid the user. And
[04:12] the aim is for the wallet to not
[04:14] necessarily need so. So how we solve
[04:17] this is draw pays into the user's wallet
[04:21] and the user then pays the rent. And
[04:23] this setup writes inside the same
[04:25] transaction as the payment. And this is
[04:28] now possible because the lookup table
[04:30] made room for this. So what the user
[04:33] gets to see is the payment. They don't
[04:35] see the setup behind it. Camino will
[04:37] lend 55% of collateral value on Nvidia
[04:41] stock token and it's and it's will
[04:43] liquidate at 65%.
[04:46] But then draw lends at low 35% arm. So
[04:50] this is a product decision that I made
[04:53] and is specific to this asset because a
[04:56] tokenized stock trades around the clock,
[04:58] but the stock market that backs them
[05:02] doesn't trade around the clock. So you
[05:04] can open a position on Saturday and
[05:08] Nvidia can then gap at Monday's opening.
[05:11] And that gap can cost the user's margin.
[05:15] 29th covers this one file because this
[05:18] is where a round error turns into
[05:19] someone's liquidation. Every money value
[05:23] in draw is a decimal, not a float point.
[05:27] What the user sees is not a health
[05:30] factor, is the actual price. Seeing
[05:33] seeing health factor 1.86
[05:36] actually means nothing to somebody
[05:38] buying a chair, but seeing some of your
[05:40] shares may be sold if Nvidia falls below
[05:44] $122,
[05:45] it's something they can act on. So, the
[05:48] pay never comes from the request. The
[05:51] server works it out from the origin the
[05:53] checkout was opened on. Otherwise,
[05:54] anybody can open a checkout, pointed at
[05:57] their wallet, and loan against someone
[05:59] else's collateral. So, the quote gets
[06:02] recalculated when the transaction is
[06:04] built. So, whatever the client thinks it
[06:07] can afford is merely just a suggestion.
[06:10] But then, there's a little exception. A
[06:12] future intro allows a user to send money
[06:15] to their own wallet or any other Solana
[06:17] wallets. And in this case, the
[06:19] designation can come from the request by
[06:22] allowing the user to type in the Solana
[06:24] address. But then came another issue.
[06:26] The Solana address is 32-bytes of base
[06:29] 58 and nothing more. So, every string of
[06:33] the right shape decodes cleanly and is
[06:36] this valid tells you almost nothing. And
[06:39] the transfer made on chain is final. So,
[06:41] I had to find a way to ask the chain
[06:44] what the account actually is to confirm
[06:47] that it's actually a wallet. So, a token
[06:50] account gets rejected and this one is
[06:53] the one that will cost people real money
[06:55] because a token account and a wallet are
[06:56] both 44 characters and wallets display
[07:00] their own right next to a balance. A
[07:02] program address gets refused, too. But
[07:05] then, a wallet with no history is also
[07:07] allowed, but it's flagged because from
[07:09] here a brand new wallet and a typo looks
[07:12] identical. And only the person typing it
[07:16] can differentiate between these two. So,
[07:19] we simulate before anyone signs. So, if
[07:23] it's going to fail, it will fail while
[07:26] costing nobody any money and it's easier
[07:29] to explain why it failed. So, this
[07:31] currently running on a forked mainnet
[07:34] using soft pool and real Camino reserve,
[07:37] real extra mint, real oracle account
[07:40] cloned from mainnet rather than mocked.
[07:44] So, I'm pointing it at the live mainnet
[07:48] at my environment variables, no code
[07:51] changes.
[07:53] So, isn't a lending protocol. Camino is
[07:56] and Camino is very good at it. Draw is
[07:59] then a payment layer on top turning a
[08:04] borrow into a checkout that a shop can
[08:06] add into their workflow and also making
[08:09] it very easy for people to lend against
[08:13] their tokenized stock.
