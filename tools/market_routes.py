"""Data for English-language market pages (US, UK, Australia)."""

# code, city, airport name
MARKETS = {
    'us': {
        'hreflang': 'en-US', 'locale': 'en_US', 'country': 'United States', 'label': 'United States',
        'trip': 'vacation', 'currency': 'US dollars (USD)',
        'origins': [
            ('NYC', 'New York', 'New York JFK / Newark'),
            ('LAX', 'Los Angeles', 'Los Angeles LAX'),
            ('CHI', 'Chicago', "Chicago O'Hare"),
            ('MIA', 'Miami', 'Miami International'),
            ('BOS', 'Boston', 'Boston Logan'),
            ('SFO', 'San Francisco', 'San Francisco SFO'),
        ],
        'tips': [
            'Compare several departure dates with the <a href="/index.html#search">price calendar</a>. Fares across the Atlantic can change a lot from one day to the next.',
            'Transatlantic fares are usually lowest outside the summer peak and the late-December holidays, so spring and fall can save you money.',
            'Check your passport validity and the current entry rules for %(n)s before you book. Requirements for US travelers can change.',
            'Compare nonstop flights with one-stop itineraries. A connection can cut the price noticeably, but adds travel time.',
            'Look at nearby airports as well, and set a price alert in your GoVeTrip account.',
        ],
        'faq': 'How much are flights from %(o)s to %(n)s?',
        'faq_a': 'Fares from %(o)s to %(n)s change with the season, weekday and how early you book. Compare dates with the GoVeTrip price calendar to see the lowest prices in US dollars before you continue to a partner to book.',
        'intro': 'Planning a %(trip)s from %(o)s to %(n)s? Compare flight prices by date on GoVeTrip, then continue to a trusted partner to book.',
    },
    'uk': {
        'hreflang': 'en-GB', 'locale': 'en_GB', 'country': 'United Kingdom', 'label': 'United Kingdom',
        'trip': 'holiday', 'currency': 'pounds (GBP)',
        'origins': [
            ('LON', 'London', 'London Heathrow / Gatwick'),
            ('MAN', 'Manchester', 'Manchester Airport'),
            ('EDI', 'Edinburgh', 'Edinburgh Airport'),
            ('BHX', 'Birmingham', 'Birmingham Airport'),
            ('GLA', 'Glasgow', 'Glasgow Airport'),
        ],
        'tips': [
            'Compare several departure dates with the <a href="/index.html#search">price calendar</a>. Fares can differ a lot between school holidays and term time.',
            'Midweek flights are often cheaper than Friday and Sunday departures, especially for a short city break.',
            'Check the passport validity and entry rules for %(n)s before you book, as requirements for UK travellers can change.',
            'Check the baggage allowance, because a cheap fare may not include a checked bag.',
            'Compare nearby airports, for example Gatwick and Heathrow, and set a price alert in your GoVeTrip account.',
        ],
        'faq': 'What is the cheapest way to fly from %(o)s to %(n)s?',
        'faq_a': 'The cheapest fare on the route from %(o)s to %(n)s depends on the date and how early you book. Compare dates with the GoVeTrip price calendar to see the lowest prices in pounds before you continue to a partner to book.',
        'intro': 'Looking for a %(trip)s from %(o)s to %(n)s? Compare flight prices by date on GoVeTrip, then continue to a trusted partner to book.',
    },
    'au': {
        'hreflang': 'en-AU', 'locale': 'en_AU', 'country': 'Australia', 'label': 'Australia',
        'trip': 'holiday', 'currency': 'Australian dollars (AUD)',
        'origins': [
            ('SYD', 'Sydney', 'Sydney Airport'),
            ('MEL', 'Melbourne', 'Melbourne Airport'),
            ('BNE', 'Brisbane', 'Brisbane Airport'),
            ('PER', 'Perth', 'Perth Airport'),
        ],
        'tips': [
            'Compare several departure dates with the <a href="/index.html#search">price calendar</a>. Long-haul fares from Australia can vary a lot between weeks.',
            'Flights from Australia to Europe are long-haul and usually include a stop in Asia or the Middle East. Compare itineraries by total travel time and price.',
            'A longer stopover can lower the fare and give you an extra city to visit on the way.',
            'Check your passport validity and the current entry rules for %(n)s before you book.',
            'Compare departures from nearby capital cities and set a price alert in your GoVeTrip account.',
        ],
        'faq': 'How long does it take to fly from %(o)s to %(n)s?',
        'faq_a': 'Flights from %(o)s to %(n)s are long-haul and usually include at least one stop, so the total journey depends on the route and the connection. Compare itineraries on GoVeTrip to find a good balance of price and travel time.',
        'intro': 'Dreaming of a %(trip)s in %(n)s? Compare flight prices from %(o)s by date on GoVeTrip, then continue to a trusted partner to book.',
    },
}
