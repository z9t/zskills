# NEM Wholesale Electricity Market — Key Facts

## Amber Energy Model
- Passes through wholesale NEM spot prices to residential consumers
- Prices change every 30 minutes (5-minute settlement from 2025)
- Price cap: $15,500/MWh (administered), typical range $50-300/MWh
- Feed-in tariff: varies by retailer, typically 5-12c/kWh
- Smart shift: automates battery charge during cheap periods

## Price Spike Causes
- Heatwaves (high aircon demand, reduced transmission capacity)
- Generator outages (unplanned loss of baseload)
- Transmission constraints (inter-connector limits between states)
- High demand + low renewables (still evenings, cloudy windless days)
- Administered price cap events (cumulative high prices over 7 days)

## Dr Tim's Setup
- 60 Abbott Street, Sandringham VIC 3191
- 4.095kW solar array
- Tesla Powerwall 3 (13.5kWh usable)
- Amber Energy retailer — direct wholesale pass-through
- United Energy distributor
- Import/export currently disabled by Dr Tim (May 2026)

## Arbitrage Math
- Charge battery at ~5c/kWh (overnight off-peak)
- Export during spike at $15/kWh = $14.95/kWh profit
- Powerwall 3 round-trip efficiency: ~90%
- Each full cycle at $15/kWh spike = ~$180 revenue
- But: spikes are rare, export requires PTO, and battery warranty limits

## Key Metrics for Clim
- Daily cost: grid import × spot price
- Daily revenue: solar export × FiT  
- Self-consumption savings: solar used directly vs grid import avoided
- Peak shaving: battery discharge during high-price periods
- Spike window analysis: how often does price exceed $1/kWh?

## Australian Solar Facts (2025-2026)
- Residential install cost: ~$0.80-1.20/watt installed
- Typical 6.6kW system: $4,000-8,000
- STC rebate: reduces cost by ~30%
- Average payback: 3-5 years
- Panel efficiency: 20-23% for modern residential panels
