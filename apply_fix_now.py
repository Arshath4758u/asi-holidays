import pathlib

def sub(path, old, new, count=1):
    p = pathlib.Path(path)
    t = p.read_text(encoding="utf8")
    assert t.count(old) == count, (path, old[:70], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf8")
    print("updated", path)

# AI planner: stop common words like "long", "near" from matching random tours
sub("backend/ai/services.py",
    'STOP = {"holiday", "holidays", "tour", "tours", "trip", "package", "packages", "for", ',
    'STOP = {"holiday", "holidays", "tour", "tours", "trip", "package", "packages", "long", "weekend", "near", "want", "looking", "need", "some", "good", "best", "nice", "for", ')

# Destination menu: each place opens its own page, so Saudi shows only Saudi
sub("frontend/src/components/DestinationsMenu.jsx",
    'to={`/destinations#${slugOf(place)}`}',
    'to={`/destinations/${slugOf(place)}`}')

# Footer: remove the quote-checker link, make the long weekend link clearer
sub("frontend/src/components/Footer.jsx",
    '          <p><Link to="/check-my-quote">Check another agency\'s quote</Link></p>\n', '')
sub("frontend/src/components/Footer.jsx",
    '<Link to="/leave-planner">Plan a long weekend</Link>',
    '<Link to="/leave-planner">Plan a long weekend with your leave days</Link>')

# Group trip room: plain explanation
sub("frontend/src/pages/RoomNew.jsx",
    'Pick 2 to 5 packages. Share one link so family and friends can vote and see the cost per person.',
    'Each person in your group votes for the trips they like. Pick 2 to 5 options, share one link, and everyone sees the cost per person for each option. The group decides together without long chats.')

# Long weekend planner: clearer explanation
sub("frontend/src/pages/LeavePlanner.jsx",
    'Tell us how many leave days you have. We find the longest breaks that fit, including weekends and public holidays.',
    'Enter the leave days you can take. We check every month of the year and show the longest breaks you can make, counting weekends and public holidays, with the holidays named for each break.')

# Questions page: plain wording
sub("frontend/src/pages/Faq.jsx",
    'Ask a question about your trip. Answers come from our approved policy text.',
    'Ask about bookings, payments, cancellations or anything else. Answers come only from our approved policy text. If we do not have an answer, a consultant replies on WhatsApp.')

print("all updates applied")
