import pytest
from parsers import parse_financial_table


class TestParseFinancialTable:
    sample = """
        vendors, or liquidations, and expected recoverable values of each disposition category. These assumptions about future
        disposition of inventory are inherently uncertain and changes in our estimates and assumptions may cause us to realize material
        write-downs in the future. As a measure of sensitivity, for every 1% of additional inventory valuation allowance as of
        December 31, 2024, we would have recorded an additional cost of sales of approximately $365 million.

        In addition, we enter into supplier commitments for certain electronic device components and certain products. These
        commitments are based on forecasted customer demand. If we reduce these commitments, we may incur additional costs.

        Income Taxes

        We are subject to income taxes in the U.S. (federal and state) and numerous foreign jurisdictions. Tax laws, regulations,
        administrative practices, principles, and interpretations in various jurisdictions may be subject to significant change, with or
        without notice, due to economic, political, and other conditions, and significant judgment is required in evaluating and
        estimating our provision and accruals for these taxes. There are many transactions that occur during the ordinary course of
        business for which the ultimate tax determination is uncertain. In addition, our actual and forecasted earnings are subject to
        change due to economic, political, and other conditions and significant judgment is required in determining our ability to use
        our deferred tax assets.

        Our effective tax rates could be affected by numerous factors, such as changes in our business operations, acquisitions,
        investments, entry into new businesses and geographies, intercompany transactions, the relative amount of our foreign earnings,
        including earnings being lower than anticipated in jurisdictions where we have lower statutory rates and higher than anticipated
        in jurisdictions where we have higher statutory rates, losses incurred in jurisdictions for which we are not able to realize related
        tax benefits, the applicability of special tax regimes, changes in foreign exchange rates, changes in our stock price, changes to
        our forecasts of income and loss and the mix of jurisdictions to which they relate, changes in our deferred tax assets and
        liabilities and their valuation, changes in the laws, regulations, administrative practices, principles, and interpretations related to
        tax, including changes to the global tax framework, competition, and other laws and accounting rules in various jurisdictions. In
        addition, a number of countries have enacted or are actively pursuing changes to their tax laws applicable to corporate
        multinationals.

        We are also currently subject to tax controversies in various jurisdictions, and these jurisdictions may assess additional
        income tax liabilities against us. Developments in an audit, investigation, or other tax controversy could have a material effect
        on our operating results or cash flows in the period or periods for which that development occurs, as well as for prior and
        subsequent periods. We regularly assess the likelihood of an adverse outcome resulting from these proceedings to determine the
        adequacy of our tax accruals. Although we believe our tax estimates are reasonable, the final outcome of audits, investigations,
        and any other tax controversies could be materially different from our historical income tax provisions and accruals.

        Liquidity and Capital Resources
        Cash flow information is as follows (in millions):

        Year Ended December 31,

        20032024
        Cash provided by (used in):
        Operating activities $ 84,946 $ 115,877
        Investing activities (49,833) (94,342)
        Financing activities (15,879) (11,812)

        Our principal sources of liquidity are cash flows generated from operations and our cash, cash equivalents, and
        marketable securities balances, which, at fair value, were $86.8 billion and $101.2 billion as of December 31, 2023 and 2024.
        Amounts held in foreign currencies were $23.5 billion and $25.5 billion as of December 31, 2023 and 2024. Our foreign
        currency balances include British Pounds, Canadian Dollars, Euros, Indian Rupees, and Japanese Yen.

        Cash provided by (used in) operating activities was $84.9 billion and $115.9 billion in 2023 and 2024. Our operating cash
        flows result primarily from cash received from our consumer, seller, developer, enterprise, and content creator customers, and
        advertisers, offset by cash payments we make for products and services, employee compensation, payment processing and
        related transaction costs, operating leases, and interest payments. Cash received from our customers and other activities
        generally corresponds to our net sales. The increase in operating cash flow in 2024, compared to the prior year, was due to an
        increase in net income (loss), excluding non-cash expenses, and changes in working capital. Working capital at any specific
        point in time is subject to many variables, including variability in demand, inventory management and category expansion, the
        timing of cash receipts and payments, customer and vendor payment terms, and fluctuations in foreign exchange rates.

        Cash provided by (used in) investing activities corresponds with cash capital expenditures, including leasehold
        improvements, incentives received from property and equipment vendors, proceeds from asset sales, cash outlays for

        22"""

    sample2 = """
    Results of Operations

    We have organized our operations into three segments: North America, International, and AWS. These segments reflect
    the way the Company evaluates its business performance and manages its operations. See Item 8 of Part IL, “Financial
    Statements and Supplementary Data — Note 10 — Segment Information.”

    Overview

    Macroeconomic factors, including changes in inflation and interest rates, global economic and geopolitical developments,
    and the development and adoption of technologies and services, including artificial intelligence, have direct and indirect
    impacts on our results of operations that are difficult to isolate and quantify. These could affect customer demand for our
    products and services, our ability to predict growth needs, expenses, and the benefits we gain from new technologies. We
    expect some or all of them to continue to impact our operations into Q1 2025.

    Net Sales

    Net sales include product and service sales. Product sales represent revenue from the sale of products and related shipping
    fees and digital media content where we record revenue gross. Service sales primarily represent third-party seller fees, which
    includes commissions and any related fulfillment and shipping fees, AWS sales, advertising services, Amazon Prime
    membership fees, and certain digital media content subscriptions. Net sales information is as follows (in millions):

    Year Ended December 31,

    2023 2024
    Net Sales:
    North America $ 352,828 $ 387,497
    International 131,200 142,906
    AWS 90,757 107,556
    Consolidated $ 574,785 $ 637,959
    Year-over-year Percentage Growth:
    North America 12 % 10 %
    International 11 9
    AWS 13 19
    Consolidated 12 11
    Year-over-year Percentage Growth, excluding the effect of foreign exchange rates:
    North America 12 % 10 %
    International 11 10
    AWS 13 19
    Consolidated 12 11
    Net Sales Mix:
    North America 61% 61%
    International 23 22
    AWS 16 17
    Consolidated 100 % 100 %

    Sales increased 11% in 2024, compared to the prior year. Changes in foreign exchange rates reduced net sales by
    $2.3 billion in 2024. For a discussion of the effect of foreign exchange rates on sales growth, see “Effect of Foreign Exchange
    Rates” below.

    North America sales increased 10% in 2024, compared to the prior year. The sales growth primarily reflects increased
    unit sales, including sales by third-party sellers, advertising sales, and subscription services. Increased unit sales were driven
    largely by our continued focus on price, selection, and convenience for our customers, including from our fast shipping offers.
    Changes in foreign exchange rates reduced North America net sales by $462 million in 2024.

    International sales increased 9% in 2024, compared to the prior year. The sales growth primarily reflects increased unit
    sales, including sales by third-party sellers, advertising sales, and subscription services. Increased unit sales were driven largely
    by our continued focus on price, selection, and convenience for our customers, including from our fast shipping offers. Changes
    in foreign exchange rates reduced International net sales by $1.8 billion in 2024.

    24
    """

    sample3 = """
    net” as of December 31, 2023 and those acquired during the year ended December 31, 2024, was a reduction in depreciation
    and amortization expense of $3.2 billion and a benefit to net income of $2.5 billion, or $0.23 per basic share and $0.23 per
    diluted share.

    These server and networking equipment useful life changes primarily impact our AWS segment.

    For the year ended December 31, 2022, we recorded approximately $1.1 billion, of which $720 million was recorded in
    the fourth quarter, of impairments of property and equipment and operating leases primarily related to physical stores. These
    charges were recorded in “Other operating expense (income), net” and primarily impacted our North America segment. For the
    year ended December 31, 2022, we also recorded expenses of approximately $480 million, primarily in “Fulfillment,” primarily
    relating to terminating contracts for certain leases not yet commenced as well as other purchase commitments, which primarily
    impacted our North America segment.

    For the year ended December 31, 2022, we recorded approximately $720 million, of which $640 million was recorded in
    the fourth quarter, of estimated severance costs primarily related to planned role eliminations. These charges were recorded
    primarily in “Technology and infrastructure,” “Fulfillment,” and “General and administrative” and primarily impacted our
    North America segment.

    Charges for impairment, expenses for terminating contracts and other commitments, and severance costs were not
    material to our consolidated results of operations for the years ended December 31, 2023 and 2024.

    Supplemental Cash Flow Information

    The following table shows supplemental cash flow information (in millions):

    Year Ended December 31,



    2022 2023 2024

    SUPPLEMENTAL CASH FLOW INFORMATION:
    Cash paid for interest on debt, net of capitalized interest $ 1,561 $ 2,608 $ 1,858
    Cash paid for operating leases $ 8,633 $ 10,453 $ 12,341
    Cash paid for interest on finance leases $ 374 $ 308 $ 287
    Cash paid for interest on financing obligations $ 207 $ 196 $ 219
    Cash paid for income taxes, net of refunds $ 6,035 §$ 11,179 $ 12,308
    Assets acquired under operating leases $ 18,800 $ 14,052 $ 15,424
    Property and equipment acquired under finance leases, net of remeasurements and
    modifications $ 675 $ 642 $ 854
    Property and equipment recognized during the construction period of build-to-suit lease
    arrangements $ 3,187 $ 357 $ 97
    Property and equipment derecognized after the construction period of build-to-suit lease
    arrangements, with the associated leases recognized as operating $ 5,158 §$ 1,374 $ —_—

    Earnings Per Share

    Basic earnings per share is calculated using our weighted-average outstanding common shares. Diluted earnings per share
    is calculated using our weighted-average outstanding common shares including the dilutive effect of stock awards as
    determined under the treasury stock method. In periods when we have a net loss, stock awards are excluded from our
    calculation of earnings per share as their inclusion would have an antidilutive effect.

    The following table shows the calculation of diluted shares (in millions):

    Year Ended December 31,

    

    2022 2023 2024
    Shares used in computation of basic earnings per share 10,189 10,304 10,473
    Total dilutive effect of outstanding stock awards _— 188 248
    Shares used in computation of diluted earnings per share 10,189 10,492 10,721

    

    42
    """

    def test_parse_financial_table_one(self):
        expected = [(' ', '2003', '2024'),
                    ('Cash provided by (used in):', None),
                    ('Operating activities', '84946', '115877'),
                    ('Investing activities', '49833', '94342'),
                    ('Financing activities', '15879', '11812')]

        result = parse_financial_table(self.sample)
        assert result == expected

    def test_parse_financial_table_two(self):
        expected = [(' ', '2023', '2024'),
                    ('Net Sales:', None),
                    ('North America', '352828', '387497'),
                    ('International', '131200', '142906'),
                    ('AWS', '90757', '107556'),
                    ('Consolidated', '574785', '637959'),
                    ('Year-over-year Percentage Growth:', None),
                    ('North America', '12', '10'),
                    ('International', '11', '9'),
                    ('AWS', '13', '19'),
                    ('Consolidated', '12', '11'),
                    ('Year-over-year Percentage Growth, excluding the effect of foreign exchange rates:', None),
                    ('North America', '12', '10'),
                    ('International', '11', '10'),
                    ('AWS', '13', '19'),
                    ('Consolidated', '12', '11'),
                    ('Net Sales Mix:', None),
                    ('North America', '61', '61'),
                    ('International', '23', '22'),
                    ('AWS', '16', '17'),
                    ('Consolidated', '100', '100')]

        result = parse_financial_table(self.sample2)
        assert result == expected

    def test_hard_parse_financial_table(self):
        expected = [(' ', '2022', '2023', '2024'),
                    ('SUPPLEMENTAL CASH FLOW INFORMATION:', None),
                    ('Cash paid for interest on debt, net of capitalized interest', '1561', '2608', '1858'),
                    ('Cash paid for operating leases', '8633', '10453', '12341'),
                    ('Cash paid for interest on finance leases', '374', '308', '287'),
                    ('Cash paid for interest on financing obligations', '207', '196', '219'),
                    ('Cash paid for income taxes, net of refunds', '6035', '11179', '12308'),
                    ('Assets acquired under operating leases', '18800', '14052', '15424'),
                    ('Property and equipment acquired under finance leases, net of remeasurements and', None),
                    ('modifications', '675', '642', '854'),
                    ('Property and equipment recognized during the construction period of build-to-suit lease', None),
                    ('arrangements', '3187', '357', '97'),
                    ('Property and equipment derecognized after the construction period of build-to-suit lease', None),
                    ('arrangements, with the associated leases recognized as operating', '5158', '1374')]

        result = parse_financial_table(self.sample3)
        assert result == expected
