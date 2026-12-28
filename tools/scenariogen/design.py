"""System design exercises: write an answer, then check it against what interviewers look for."""

from .core import exercise

TEMPLATE = """
    # {title}

    ## Questions I'd ask first

    ## Numbers (users, requests per second, storage)

    ## API

    ## Data

    ## The main parts and how a request flows through them

    ## What breaks first as it grows, and what I'd do

    ## What I decided against, and why
"""


def design(slug, title, difficulty, minutes, style, tags, brief, checklist):
    exercise(
        slug, title, "System design", difficulty, minutes, style, tags, brief,
        starter={"answer.md": TEMPLATE.replace("{title}", title)}, checklist=checklist,
    )


design(
    "design-short-links", "A link shortener", "Easy", 35, "Big tech", ["Storage", "Caching"],
    """
    Design a service that turns long links into short ones and sends visitors on to the original.

    - 100 million new links a month, kept for five years.
    - 100 visits for every new link.
    - A visit must feel instant anywhere in the world.
    - Customers see how many visits each link had.
    """,
    [
        "Worked out the scale: about 40 new links and 4,000 visits a second on average, and more at peak",
        "Worked out the storage: about 6 billion links, a few terabytes",
        "Chose how codes are made, and made sure two links can't get the same one",
        "Picked a code length that covers the number of links, such as 7 letters and digits",
        "Chose a data store for simple lookups by code, and said how it is split up",
        "Put a cache in front of the store, because a few links get most visits",
        "Chose between a permanent and a temporary redirect, and saw that a permanent one hides repeat visits from the counts",
        "Counted visits outside the redirect itself, so counting can't slow it down",
        "Covered abuse: harmful links, codes that can be guessed, and limits per customer",
    ],
)

design(
    "design-photo-upload", "Photo uploads", "Easy", 35, "Startup", ["Storage", "Queues"],
    """
    Design photo uploads for a marketplace app where people sell second-hand things.

    - 200,000 photos a day, up to 15 MB each, mostly from phones on bad connections.
    - Every photo is shown in three sizes.
    - A photo must appear in the listing within a few seconds.
    - The team is four engineers.
    """,
    [
        "Worked out the scale: a few uploads a second, and a few terabytes a day at worst",
        "Sent photos straight from the phone to file storage with a short-lived signed link, not through the app servers",
        "Kept the photos in file storage and only their details in the database",
        "Made the three sizes in the background, from a queue",
        "Made that work safe to repeat, because a queue can deliver a job twice",
        "Showed something useful while the sizes aren't ready yet",
        "Served photos through a CDN, with addresses that never change content",
        "Handled failed and abandoned uploads: retry, resume and clean up",
        "Checked file type and size on the server, and removed the location from the photo",
        "Kept it small enough for four engineers, using managed services",
    ],
)

design(
    "design-leaderboard", "A game leaderboard", "Easy", 35, "Startup", ["Sorted data", "Caching"],
    """
    Design the leaderboard for a mobile game.

    - 5 million players a day, and 2,000 score updates a second at peak.
    - Show the top 100, and each player's own rank with the five players above and below.
    - A new score shows up within a second.
    - There's a new leaderboard every week, and old ones can still be viewed.
    """,
    [
        "Asked whether a player's best, latest or total score counts",
        "Saw that counting everyone with a higher score is too slow for every request",
        "Chose a structure that keeps scores sorted, such as a sorted set in memory",
        "Checked that it fits: 5 million entries are a few hundred megabytes, so one machine can hold it",
        "Kept the scores in a lasting store too, so the leaderboard can be rebuilt",
        "Said how ties are ordered",
        "Gave every week its own leaderboard, and moved finished ones to cheaper storage",
        "Cached the top 100, which everyone looks at",
        "Didn't trust scores sent by the phone: checked them on the server",
    ],
)

design(
    "design-chat", "Group chat", "Medium", 45, "Big tech", ["Real time", "Ordering"],
    """
    Design a messaging app with one-to-one and group chats.

    - 50 million people a day, each sending 40 messages. Groups have up to 500 members.
    - Messages arrive within a second when both people are online.
    - Nobody loses messages by being offline, and everyone in a chat sees the same order.
    - People use a phone and a laptop at the same time.
    """,
    [
        "Worked out the scale: about 25,000 messages a second on average, and several times that at peak",
        "Used a lasting connection such as WebSockets for delivery, and said how many connections a server holds",
        "Knew which server each person is connected to, and how a message gets to that server",
        "Saved a message before telling the sender it was sent",
        "Gave messages a number per chat, instead of trusting clocks for the order",
        "Handled resends with an id made by the sender, so nothing shows up twice",
        "Let each device say what it has seen, and fetch what it missed",
        "Stored messages by chat and number, so a chat's latest messages are one quick read",
        "Treated groups differently: said what a message to 500 members costs",
        "Covered push notifications for people who are offline",
        "Said what happens when a connection server goes down and everyone reconnects at once",
    ],
)

design(
    "design-news-feed", "A social feed", "Medium", 45, "Big tech", ["Fan-out", "Caching"],
    """
    Design the home feed of a social network: recent posts from the people you follow, newest first.

    - 100 million people a day open the feed 10 times each. There are 50 million new posts a day.
    - Most people follow a few hundred others. Some accounts have 50 million followers.
    - The feed opens within 200 ms.
    - A post may take a few seconds to reach followers.
    """,
    [
        "Worked out the scale: about 12,000 feed requests and 600 posts a second on average",
        "Compared building feeds when somebody posts with building them when somebody reads",
        "Saw that accounts with millions of followers break the first way, and mixed the two",
        "Stored only post ids in the prepared feeds, and kept a limited number per person",
        "Did the work of spreading a post in the background, from a queue",
        "Paged with a marker such as the last post seen, not with page numbers that shift",
        "Handled deleted posts, blocked people and new follows",
        "Skipped or delayed prepared feeds for people who rarely open the app",
        "Said what the feed shows when the cache is lost or part of the system is down",
        "Named what to measure: how fast feeds open, and how long posts take to arrive",
    ],
)

design(
    "design-ticket-sales", "Concert ticket sales", "Medium", 45, "Startup", ["Consistency", "Payments"],
    """
    Design ticket sales for big concerts.

    - Sales open at a set time. Up to 500,000 people arrive in the first minute for 20,000 numbered seats.
    - People pick seats on a map and then have 10 minutes to pay.
    - A seat is never sold twice.
    - Payments go through another company, which is sometimes slow or down.
    """,
    [
        "Treated the opening rush as the hard part: 25 people for every seat, all at once",
        "Used a waiting room or queue, so the ticket system only gets as many people as it can handle",
        "Held a seat with one atomic step, such as an update that only works if the seat is still free",
        "Gave every hold an end time, and freed the seat even if nobody cleans up",
        "Allowed the seat map to be slightly out of date, but never the hold itself",
        "Made payment requests safe to repeat with a unique key",
        "Decided what happens when a payment succeeds after the hold ended",
        "Wrote each order's state down, so a crash halfway can be picked up again",
        "Chose correct over available for the seats, and said why",
        "Covered bots and limits per person",
    ],
)

design(
    "design-ride-matching", "Ride matching", "Hard", 60, "Big tech", ["Location", "Real time"],
    """
    Design the part of a ride app that matches riders with nearby drivers.

    - 1 million drivers online send their location every 4 seconds.
    - 200 ride requests a second at peak in the whole world, with sudden peaks in one city.
    - A rider gets a driver within 10 seconds. A driver never gets two rides at once.
    - A city keeps working when another region is down.
    """,
    [
        "Worked out the scale: 250,000 location updates a second is the big number, not the ride requests",
        "Kept current locations in memory, and didn't write every update to the main database",
        "Divided the map into cells (geohash, S2 or H3) to find drivers nearby",
        "Searched the neighbouring cells too, and handled cells that are nearly empty or very full",
        "Ranked by travel time instead of distance in a straight line",
        "Reserved a driver with one atomic step that ends by itself, so nobody gets two offers",
        "Handled drivers who say no, don't answer or lose their connection",
        "Split the system by city or region, so a failure stays local",
        "Described a ride as a set of states with allowed steps, stored safely",
        "Said how a sudden peak in one city is handled, including one cell that gets most of the traffic",
        "Compared matching each request at once with matching in small batches",
    ],
)

design(
    "design-metrics", "Metrics and alerts", "Hard", 60, "Startup", ["Time series", "Streaming"],
    """
    Design a monitoring product. Customers' servers send numbers such as `checkout.errors` with labels, and customers see graphs and get alerts.

    - 2 million data points a second from 10,000 customers.
    - Data shows up in graphs within 10 seconds. Alerts go out within a minute.
    - Full detail is kept for 15 days, and hourly numbers for a year.
    - One customer's mistake must not hurt the others.
    """,
    [
        "Worked out the scale: 2 million points a second is over 170 billion a day, so size per point decides the cost",
        "Put a lasting log or queue between receiving and storing, to survive peaks and outages",
        "Chose storage made for time series, and said why it packs well",
        "Split the data by customer and series, and by time, so old data can be dropped cheaply",
        "Saw that too many different label values is the main danger, and set limits per customer",
        "Made hourly summaries that can be combined, and knew that averages of percentiles are wrong",
        "Handled late and repeated data points",
        "Kept alerts apart from graphs, so slow graphs can't delay them",
        "Avoided false alarms and floods: a minimum duration, grouping, and an alert when data stops coming",
        "Kept customers apart with limits and fair sharing, for both sending and reading",
        "Said who watches the monitoring system itself",
    ],
)
