> For the full documentation index, see: https://massive.com/docs/llms.txt

# Indices Overview

Massive offers comprehensive historical market data for over 10,000+ indices through accessible CSV Flat Files. Our datasets encompass daily and historical values, aggregates, and reference information from leading global index providers, including S&P, Nasdaq, Dow Jones, FTSE Russell, MSCI, and others. Utilizing Flat Files enables streamlined access to extensive historical index data, ideal for market analysis, strategy backtesting, benchmarking, and research, all without the complexity of multiple API requests.

## Available Datasets

Browse the datasets available for Indices Flat Files. Each row links to its dedicated documentation, with a short description and the dataset path.

| Datasets | Description | Path |
| --- | --- | --- |
| **Day Aggregates** | | |
| [All Feeds (Deprecated for Business)](https://massive.com/docs/flat-files/indices/day-aggregates/all-feeds.md) | Candlestick data for every indices feed in one file, with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices/day_aggs_v1` |
| [Cboe Main](https://massive.com/docs/flat-files/indices/day-aggregates/cboe-main.md) | Candlestick data for Cboe Main indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_main/day_aggs_v1` |
| [Cboe Global Indices (CGI)](https://massive.com/docs/flat-files/indices/day-aggregates/cboe-cgi.md) | Candlestick data for Cboe CGI indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_cgi/day_aggs_v1` |
| [Cboe FTSE](https://massive.com/docs/flat-files/indices/day-aggregates/cboe-ftse.md) | Candlestick data for Cboe FTSE indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_ftse/day_aggs_v1` |
| [Cboe MSCI](https://massive.com/docs/flat-files/indices/day-aggregates/cboe-msci.md) | Candlestick data for Cboe MSCI indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_msci/day_aggs_v1` |
| [Cboe CCCY](https://massive.com/docs/flat-files/indices/day-aggregates/cboe-cccy.md) | Candlestick data for Cboe CCCY indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_cccy/day_aggs_v1` |
| [Cboe iNAV](https://massive.com/docs/flat-files/indices/day-aggregates/cboe-inav.md) | Candlestick data for Cboe iNAV indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_inav/day_aggs_v1` |
| [Cboe Morningstar](https://massive.com/docs/flat-files/indices/day-aggregates/cboe-mstar.md) | Candlestick data for Cboe Morningstar indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_mstar/day_aggs_v1` |
| [Nasdaq GIDS](https://massive.com/docs/flat-files/indices/day-aggregates/nasdaq-gids.md) | Candlestick data for Nasdaq GIDS indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_nasdaq_gids/day_aggs_v1` |
| [CME Dow Jones](https://massive.com/docs/flat-files/indices/day-aggregates/cme-dow-jones.md) | Candlestick data for CME Dow Jones indices with daily open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cme_dow_jones/day_aggs_v1` |
| **Minute Aggregates** | | |
| [All Feeds (Deprecated for Business)](https://massive.com/docs/flat-files/indices/minute-aggregates/all-feeds.md) | Candlestick data for every indices feed in one file, with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices/minute_aggs_v1` |
| [Cboe Main](https://massive.com/docs/flat-files/indices/minute-aggregates/cboe-main.md) | Candlestick data for Cboe Main indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_main/minute_aggs_v1` |
| [Cboe Global Indices (CGI)](https://massive.com/docs/flat-files/indices/minute-aggregates/cboe-cgi.md) | Candlestick data for Cboe CGI indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_cgi/minute_aggs_v1` |
| [Cboe FTSE](https://massive.com/docs/flat-files/indices/minute-aggregates/cboe-ftse.md) | Candlestick data for Cboe FTSE indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_ftse/minute_aggs_v1` |
| [Cboe MSCI](https://massive.com/docs/flat-files/indices/minute-aggregates/cboe-msci.md) | Candlestick data for Cboe MSCI indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_msci/minute_aggs_v1` |
| [Cboe CCCY](https://massive.com/docs/flat-files/indices/minute-aggregates/cboe-cccy.md) | Candlestick data for Cboe CCCY indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_cccy/minute_aggs_v1` |
| [Cboe iNAV](https://massive.com/docs/flat-files/indices/minute-aggregates/cboe-inav.md) | Candlestick data for Cboe iNAV indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_inav/minute_aggs_v1` |
| [Cboe Morningstar](https://massive.com/docs/flat-files/indices/minute-aggregates/cboe-mstar.md) | Candlestick data for Cboe Morningstar indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cboe_mstar/minute_aggs_v1` |
| [Nasdaq GIDS](https://massive.com/docs/flat-files/indices/minute-aggregates/nasdaq-gids.md) | Candlestick data for Nasdaq GIDS indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_nasdaq_gids/minute_aggs_v1` |
| [CME Dow Jones](https://massive.com/docs/flat-files/indices/minute-aggregates/cme-dow-jones.md) | Candlestick data for CME Dow Jones indices with minute-by-minute open, high, low, and close values aggregated from all ticks throughout the day. | `S3 us_indices_cme_dow_jones/minute_aggs_v1` |
| **Values** | | |
| [All Feeds (Deprecated for Business)](https://massive.com/docs/flat-files/indices/values/all-feeds.md) | A daily record of tick-by-tick values for every indices feed in one file, covering a comprehensive set of indices including S&P, Nasdaq, Dow Jones, and more, as a daily downloadable S3 file. | `S3 us_indices/values_v1` |
| [Cboe Main](https://massive.com/docs/flat-files/indices/values/cboe-main.md) | A daily record of tick-by-tick values for Cboe Main indices as a daily downloadable S3 file. | `S3 us_indices_cboe_main/values_v1` |
| [Cboe Global Indices (CGI)](https://massive.com/docs/flat-files/indices/values/cboe-cgi.md) | A daily record of tick-by-tick values for Cboe Global Indices (CGI) indices as a daily downloadable S3 file. | `S3 us_indices_cboe_cgi/values_v1` |
| [Cboe FTSE](https://massive.com/docs/flat-files/indices/values/cboe-ftse.md) | A daily record of tick-by-tick values for Cboe FTSE indices as a daily downloadable S3 file. | `S3 us_indices_cboe_ftse/values_v1` |
| [Cboe MSCI](https://massive.com/docs/flat-files/indices/values/cboe-msci.md) | A daily record of tick-by-tick values for Cboe MSCI indices as a daily downloadable S3 file. | `S3 us_indices_cboe_msci/values_v1` |
| [Cboe CCCY](https://massive.com/docs/flat-files/indices/values/cboe-cccy.md) | A daily record of tick-by-tick values for Cboe CCCY indices as a daily downloadable S3 file. | `S3 us_indices_cboe_cccy/values_v1` |
| [Cboe iNAV](https://massive.com/docs/flat-files/indices/values/cboe-inav.md) | A daily record of tick-by-tick values for Cboe iNAV indices as a daily downloadable S3 file. | `S3 us_indices_cboe_inav/values_v1` |
| [Cboe Morningstar](https://massive.com/docs/flat-files/indices/values/cboe-mstar.md) | A daily record of tick-by-tick values for Cboe Morningstar indices as a daily downloadable S3 file. | `S3 us_indices_cboe_mstar/values_v1` |
| [Nasdaq GIDS](https://massive.com/docs/flat-files/indices/values/nasdaq-gids.md) | A daily record of tick-by-tick values for Nasdaq GIDS indices as a daily downloadable S3 file. | `S3 us_indices_nasdaq_gids/values_v1` |
| [CME Dow Jones](https://massive.com/docs/flat-files/indices/values/cme-dow-jones.md) | A daily record of tick-by-tick values for CME Dow Jones indices as a daily downloadable S3 file. | `S3 us_indices_cme_dow_jones/values_v1` |

## Index feeds

Day aggregates, minute aggregates and values are available for each index feed, in its own folder.

| Feed | Folder |
| --- | --- |
| All feeds | `us_indices` |
| Cboe Main | `us_indices_cboe_main` |
| Cboe Global Indices (CGI) | `us_indices_cboe_cgi` |
| Cboe FTSE | `us_indices_cboe_ftse` |
| Cboe MSCI | `us_indices_cboe_msci` |
| Cboe CCCY | `us_indices_cboe_cccy` |
| Cboe iNAV | `us_indices_cboe_inav` |
| Cboe Morningstar | `us_indices_cboe_mstar` |
| Nasdaq GIDS | `us_indices_nasdaq_gids` |
| CME Dow Jones | `us_indices_cme_dow_jones` |

Business users subscribe to each index feed separately and download from that feed's folder. Individual plans include every feed folder and the `us_indices` folder, which holds all feeds in one file per day. The `us_indices` folder is deprecated for business plans, and business access to it will be removed.

## Data Availability and Frequency
Indices Flat Files are updated daily, reflecting the final calculated values of indices at market close. Most indices align with standard U.S. market hours:

- Regular Market Hours: Monday through Friday, 9:30 AM to 4:00 PM Eastern Time (ET)

Certain indices may include values calculated during pre-market and after-hours sessions depending on their specific methodologies and underlying assets. The finalized daily datasets become available for download by approximately 11:00 AM ET the following day. All timestamps in the datasets are provided as Unix timestamps (seconds since epoch, UTC). When converting these timestamps into human-readable form (e.g., market open at 9:30 AM), remember they represent UTC time, not Eastern Time (ET). To correctly align data with market hours or dates, you'll need to explicitly convert timestamps from UTC to ET during your analysis.

## Robust and Comprehensive Historical Data
Our Flat Files source index data directly from major exchanges and index providers, ensuring accuracy, completeness, and timeliness. Providers include:

- Standard & Poor's (S&P)
- Nasdaq
- Dow Jones
- FTSE Russell
- Morgan Stanley Capital International (MSCI)
- Morningstar
- Cboe Global Indices (CGI)
- Societe Generale

By aggregating data directly from these reputable sources, we ensure high-quality, reliable index market data suitable for both professional and retail market analyses.

## Simplifying Historical Data Access
Flat Files significantly simplify the process of acquiring and managing historical indices data. Rather than using numerous individual API calls, you can efficiently download large structured datasets. This approach streamlines tasks such as:

- Historical index performance research
- Benchmarking and comparative analyses
- Backtesting investment and trading strategies
- Risk modeling and scenario analyses
- Regulatory reporting and compliance

## Data Structure and Formats
Indices Flat Files are delivered in structured CSV format, featuring consistent headers and easy integration into analytical workflows. These datasets include:

- Index values: Daily and historical closing and intraday index levels
- Aggregates: Minute and daily Aggregates, with open, high, low, close, and volume (OHLCV) data

This structured format allows for effortless integration, analysis, and automated processing across diverse use cases and analytical environments.

## Regulatory Compliance
Massive adheres strictly to all regulatory and licensing requirements associated with distributing index market data. Our compliance-focused approach ensures users, from individual researchers to institutional analysts, can confidently integrate our datasets into their applications and analyses.

## Next Steps
Begin exploring our Indices Flat Files directly through the integrated File Browser or configure your preferred S3-compatible client for automated downloads. Consult our comprehensive documentation to integrate our extensive historical index datasets seamlessly into your analytical tools and processes.
