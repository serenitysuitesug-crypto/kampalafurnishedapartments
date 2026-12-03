"""
Blog posts. Each post becomes a page at /blog/<slug>/ and is listed,
newest first, at /blog/.

Same fields as guides (see guides.py), plus "date" (when it was first
published). Placeholders in {curly braces} are filled in by build.py:
  {ntinda_from} {kisaasi_from} {ntinda_count} {kisaasi_count}
  {whatsapp_link} {call} {checkin} {checkout} {weekly_off} {monthly_off} {pickup_price}
To add a post, copy the dictionary below, put it at the top of the list
and change its fields. Then run: python3 _build/build.py
"""

POSTS = [
    {
        "slug": "christmas-and-new-year-in-kampala",
        "title": "Christmas and New Year in Kampala: A Visitor's Guide",
        "seo_title": "Christmas & New Year in Kampala: What to Know and Do",
        "description": "Spending Christmas or New Year in Kampala? Public holiday dates, church services, carols, New Year's Eve fireworks, getting around and tips for booking your stay.",
        "summary": "Holiday dates, carols and church services, New Year's Eve, getting around and booking tips for the festive season.",
        "date": "2026-12-03",
        "updated": "2026-12-03",
        "icon": "bi-tree",
        "area": None,
        "body": """
<p class="lead">December is one of the liveliest times to be in Kampala. Families come home from abroad, churches fill up for carols and midnight services, and the city counts down to the New Year with music and fireworks. If you're planning to spend the festive season here, this guide covers what to expect and how to plan your stay.</p>

<h2>Holiday dates for 2026–2027</h2>
<ul>
  <li><strong>Christmas Day:</strong> Friday 25 December 2026 (public holiday)</li>
  <li><strong>Boxing Day:</strong> Saturday 26 December 2026 (public holiday)</li>
  <li><strong>New Year's Day:</strong> Friday 1 January 2027 (public holiday)</li>
</ul>
<p>With Christmas on a Friday, many people get a long weekend from 25 to 27 December. Government offices and banks close on the public holidays. Supermarkets, malls, restaurants and pharmacies mostly stay open, sometimes with shorter hours on Christmas Day.</p>

<h2>What Kampala feels like at Christmas</h2>
<p>In the week before Christmas, many Kampala residents travel "to the village" to celebrate with family upcountry. Markets, bus parks and roads leaving the city are very busy in those days, and transport fares often go up. Once people have left, the city itself is usually calmer than normal over Christmas and Boxing Day, with lighter traffic, before it fills up again for New Year.</p>
<p>The malls and supermarkets are decorated, there are Christmas markets and family events in hotel gardens, and the shopping rush peaks in the last few days before the 25th. Do your food shopping a few days early if you plan to cook a Christmas meal in your apartment.</p>

<h2>Carols and Christmas services</h2>
<p>Church is at the heart of Christmas in Uganda, and visitors are welcome at most services. Popular choices in Kampala include:</p>
<ul>
  <li><strong>Rubaga Cathedral</strong> (Catholic): a Christmas Eve vigil Mass and several services on Christmas Day.</li>
  <li><strong>All Saints Cathedral, Nakasero</strong> (Church of Uganda): a candlelight service on Christmas Eve and services on Christmas Day.</li>
  <li><strong>Namirembe Cathedral</strong> (Church of Uganda): on Namirembe Hill, with views over the city.</li>
  <li><strong>Watoto Church's Christmas Cantata</strong>: a large music and drama production held each December in the run-up to Christmas, which in recent years has also included the lighting of a giant Christmas tree.</li>
</ul>
<p>Service times and event dates change each year, so check the church's own announcements or social media before you go, and arrive early, because the main services are very full.</p>

<h2>New Year's Eve in Kampala</h2>
<p>New Year's Eve is a big night out. The main options are:</p>
<ul>
  <li><strong>Hotel and rooftop parties:</strong> many of the big hotels and rooftop venues hold ticketed countdown parties with music, food and fireworks at midnight. Popular events sell out, so book tickets early.</li>
  <li><strong>Fireworks:</strong> at midnight you'll see displays across the city's hills. In Uganda the police approve each fireworks display in advance, so the big shows happen at licensed venues.</li>
  <li><strong>Overnight prayer services:</strong> many churches hold all-night praise and worship services that run from the evening of the 31st into New Year's morning.</li>
</ul>
<p>If you're heading out, arrange your ride home in advance. Ride-hailing apps get very busy around midnight and fares rise with demand.</p>

<h2>Getting around over the holidays</h2>
<ul>
  <li><strong>Ride-hailing:</strong> Uber and Bolt work well across Kampala, but expect higher fares and longer waits on the 24th, the 31st and around midnight.</li>
  <li><strong>From the airport:</strong> if you're flying in, Entebbe Airport is roughly 1 to 1.5 hours from north-east Kampala. Read our <a href="/guides/entebbe-airport-to-ntinda/">airport transfer guide</a>, or book our pickup for {pickup_price} per trip.</li>
  <li><strong>Upcountry trips:</strong> if you're joining family in the village, travel a few days before Christmas or leave early in the morning to avoid the worst of the rush.</li>
</ul>

<h2>Tips for a smooth festive stay</h2>
<ul>
  <li><strong>Book early.</strong> The weeks around Christmas and New Year are busy for short-stay apartments, especially for families who need two or three bedrooms.</li>
  <li><strong>Carry some cash.</strong> Mobile money and cards work in many places, but small shops, boda bodas and markets often prefer cash, and ATMs can run low over the long weekend.</li>
  <li><strong>Watch your valuables</strong> in crowded markets, bus parks and at big events.</li>
  <li><strong>Stock up before the 25th.</strong> A furnished apartment with a full kitchen lets you cook your own Christmas meal, but shop a day or two ahead.</li>
</ul>

<h2>Where to stay</h2>
<p>Our furnished apartments are in Ntinda, Kisaasi, Kiwatule and Kulambiro in north-east Kampala: close to shops and restaurants, but away from the busiest parts of the city centre. Studios suit couples and solo travellers. Our two- and three-bedroom apartments give families space to celebrate together. Prices start from {ntinda_from} per night in Ntinda, with {weekly_off}% off stays of a week or more.</p>
<p>Send us your dates on <a href="{whatsapp_link}">WhatsApp</a> and a local host will tell you which apartments are free over Christmas and New Year.</p>
""",
        "faqs": [
            ("Is Christmas a public holiday in Uganda?",
             "Yes. Christmas Day (25 December) and Boxing Day (26 December) are both public holidays in Uganda, and New Year's Day (1 January) is a public holiday too."),
            ("Are shops open in Kampala on Christmas Day?",
             "Most supermarkets, malls, restaurants and pharmacies stay open, though some keep shorter hours on Christmas Day. Government offices and banks are closed on public holidays."),
            ("Where can I see New Year's fireworks in Kampala?",
             "Fireworks go off across the city at midnight, with the biggest displays at licensed venues such as large hotels and event grounds. Many hold ticketed New Year's Eve parties, so book early."),
            ("Should I book my apartment early for Christmas?",
             "Yes. The Christmas and New Year period is busy, so message us on WhatsApp with your dates as early as you can to get the apartment you want."),
        ],
    },
]
