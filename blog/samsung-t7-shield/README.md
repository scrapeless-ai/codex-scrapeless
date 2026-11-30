# Samsung T7 Shield for $200 or $499.99: Are They the Same Drive?

The [Codex and Scrapeless repository](https://github.com/scrapeless-ai/codex-scrapeless) includes the scripts and the saved [Google Shopping offers](../../examples/ssd-prices/snapshot/shopping.json) and [Amazon search results](../../examples/ssd-prices/snapshot/amazon.json) from this comparison.

I was looking for one particular drive: a new, black Samsung T7 Shield with 2TB of storage. On November 30, 2026, I used Scrapeless from Codex to search Google Shopping and Amazon. Google Shopping turned up a drive for **$200**. Amazon showed one for **$499.99**. Both titles said "T7 Shield." For nearly $300 in savings, the cheaper listing deserved a closer look.

The catch was right at the end of the $200 title: **1TB**. Another Google Shopping offer, this time for $300, had the full 2TB. Its title looked promising. In the record Scrapeless saved, though, the merchant was Mercari and the condition was **pre-owned**.

So which Google Shopping offer could I actually compare with Amazon's black 2TB drive?

## The same search on both sites

I searched for `Samsung T7 Shield 2TB black` on both sites. The Scrapeless Google Shopping request specified New York, and the Amazon.com request used ZIP code 10001. Google returned 36 shopping cards. Amazon's first page contained 16 organic listings and eight ads. The Amazon search prices below all come from the organic listings.

![The two Scrapeless request inputs showing the search terms, market and page settings](images/requests.png)

*The search terms match. The Google request selects Shopping, and the Amazon request asks for page one.*

Even a query that specific turned up a **$7.99** result on Amazon. The title mentioned Samsung, T7 Shield and 2TB. It also said *ProCase Carrying Case*. Those keywords described the drive that fits inside the case. I could cross that one off before sorting by price.

## Which prices belong in the comparison?

| Listing | Displayed price | What the offer covers |
| --- | ---: | --- |
| Google Shopping, Mercari | $200.00 | A 1TB T7 Shield |
| Google Shopping, Mercari | $300.00 | A 2TB T7 Shield marked pre-owned |
| Google Shopping, industrial automation parts | $601.38 | A 2TB T7 Shield with the black model number in the title. The condition field was blank. |
| Google Shopping, industrial automation parts | $601.38 | Same merchant and price. The title specifies blue. |
| Amazon, ProCase | $7.99 | A carrying case for the T7 Shield |
| Amazon, Samsung T7 Shield | $499.99 | The search title confirms 2TB. I checked the product page for the color. |

![Reading the capacity, price, merchant and condition from the saved Google Shopping response](images/shopping.png)

*For the $200 offer, read to the end of the title. For the $300 offer, look at the condition field.*

The two $601.38 offers were the easiest to mix up. One merchant listed two colors at exactly the same price. The black drive's title contained `MU-PE2T0S AM`, matching the `MU-PE2T0S/AM` model number on Samsung's page for the black 2TB drive. The blue listing said `MU-PE2T0R AM`. One letter makes the difference. If I'd copied just "Samsung, 2TB, $601.38" into a spreadsheet, I'd have lost it. [Samsung's specifications for the black 2TB model](https://www.samsung.com/us/memory-storage/portable-ssd/portable-ssd-t7-shield-usb-3-2-2tb-black-sku-mu-pe2t0s-am/)

## Did Amazon's product page also say $499.99?

Amazon's search title ended at the transfer speed and left out the color. Scrapeless also returned Amazon's product ID, `B09VLHR4JC`. I used that ID in Codex to request the product details through Scrapeless. The full page title included both **MU-PE2T0S/AM** and **Black**. The detail response showed **$499.99**, the same price as the search listing, and **In Stock**. [Saved Amazon product details](../../examples/ssd-prices/snapshot/detail.json)

![The Amazon detail response showing the price, stock status and full title with the black model number](images/detail.png)

*The price and stock status came from the product detail response. The full page title supplied the color missing from the search result.*

That nearly $300 saving disappeared as soon as I checked the capacity. The two offers I would keep side by side are **$601.38 and $499.99**. Both point to the black 2TB model, a difference of **$101.39** in displayed prices. I'd look at Amazon first because its product page confirmed its search price. I'd still check the other merchant's listing for the drive's condition. Shipping and tax would go into the comparison at checkout.

From the repository root, run these commands to inspect the saved results offline. The example also includes all three requests if you want to check today's offers. [Live collection instructions](../../examples/ssd-prices/README.md#repeat-the-collection-in-codex)

```sh
cd examples/ssd-prices
python3 report.py shopping
python3 report.py amazon
python3 report.py detail
```
