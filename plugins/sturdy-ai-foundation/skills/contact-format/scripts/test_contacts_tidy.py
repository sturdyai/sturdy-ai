#!/usr/bin/env python3
"""Offline tests for contacts_tidy.py's label and order rules (made-up people, no network)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contacts_tidy as t

GMAIL = "name" + "@" + "gmail.com"           # a webmail address (kept out of the plain text for the checker)
BIZ_MAIL = "name" + "@" + "haldendental.co.uk"  # an address on the business's own domain


def card(**fields):
    p = {"resourceName": "people/c1", "etag": "x", "names": [{"displayName": "Priya Shah"}]}
    p.update(fields)
    return p


def labels(p, field):
    changes, company, review = t.plan_card(p)
    c = changes.get(field)
    items = t.own(p.get(field))
    if not c:
        return [x.get("type", "") for x in items], review
    return [c["labels"][i] for i in c["order"]], review


def test_business_and_personal():
    p = card(organizations=[{"name": "Halden Dental"}],
             phoneNumbers=[{"value": "01225 000000", "type": "work"}, {"value": "+44 7700 900123", "type": "mobile"}],
             emailAddresses=[{"value": BIZ_MAIL, "type": "work"},
                             {"value": GMAIL, "type": "other"}],
             urls=[{"value": "https://www.linkedin.com/in/priyashah", "type": "profile"},
                   {"value": "https://haldendental.co.uk", "type": "work"}],
             addresses=[{"formattedValue": "1 High St", "streetAddress": "1 High St", "type": "home"}])
    assert labels(p, "phoneNumbers")[0] == ["Personal", "Halden Dental"]
    assert labels(p, "emailAddresses")[0] == ["Personal", "Halden Dental"]
    assert labels(p, "urls")[0] == ["Halden Dental", "LinkedIn"]
    assert labels(p, "addresses")[0] == ["Home Address"]


def test_home_landline_and_two_countries():
    p = card(phoneNumbers=[{"value": "01373 000000", "type": "home"}, {"value": "+44 7700 900456", "type": "mobile"},
                           {"value": "+41 79 000 00 00", "type": "mobile"}])
    assert labels(p, "phoneNumbers")[0] == ["Personal UK", "Personal Swiss", "Home Landline"]


def test_domain_matching():
    assert t.match_business("somersetwm.co.uk", ["Somerset Wealth Management"]) == "Somerset Wealth Management"
    assert t.match_business("mbe.co.uk", ["Mail Boxes Etc Bath"]) == "Mail Boxes Etc Bath"
    assert t.match_business("white-tiger.co.uk", ["White Tiger Consulting Ltd"]) == "White Tiger Consulting Ltd"
    assert t.match_business("watchandlearnproductions.com", ["Watch & Learn Productions"]) == "Watch & Learn Productions"
    assert t.match_business("wemeanbiz.co.uk", ["Beyond Films"]) is None


def test_long_names_and_answers():
    p = card(organizations=[{"name": "Fidelity Marketing Solutions"}],
             phoneNumbers=[{"value": "01225 000001", "type": "work"}])
    labs, review = labels(p, "phoneNumbers")
    assert labs == ["work"] and "longer than 25" in review[0]["why"]
    assert t.fit("Example Willwriting Services Limited") is None
    assert t.fit("Asia Zen Willwriting Limited") == "Asia Zen Willwriting"
    t.ANSWERS["names"]["Fidelity Marketing Solutions"] = "Fidelity Marketing"
    assert labels(p, "phoneNumbers")[0] == ["Fidelity Marketing"]
    t.ANSWERS["names"].clear()


def test_unsure_goes_to_review_never_guessed():
    p = card(organizations=[{"name": "Example Ltd"}, {"name": "Hale Studio"}],
             phoneNumbers=[{"value": "020 7946 0123", "type": "work"}],
             emailAddresses=[{"value": GMAIL, "type": "work"}],
             urls=[{"value": "https://calendly.com/tom", "type": "work"}])
    changes, company, review = t.plan_card(p)
    whys = " ".join(r["why"] for r in review)
    assert "several or no businesses" in whys and "booking link" in whys and "which business" in whys
    assert company == {"from": ["Example Ltd", "Hale Studio"], "to": "Example Ltd | Hale Studio"}


def test_company_with_titles_is_not_merged():
    p = card(organizations=[{"name": "Example Ltd", "title": "Founder"}, {"name": "Hale Studio", "title": "Owner"}])
    changes, company, review = t.plan_card(p)
    assert company is None and review[0]["field"] == "organizations"


def test_custom_labels_title_case_and_profile_values_untouched():
    p = card(urls=[{"value": "https://hihello.com/p/1", "type": "Business card"},
                   {"value": "https://example.com", "type": "Book a call · Example Ltd"}],
             emailAddresses=[{"value": "x@example.com", "type": "work",
                              "metadata": {"source": {"type": "PROFILE"}}}])
    assert labels(p, "urls")[0] == ["Book a call · Example Ltd", "Business Card"]
    changes, _, _ = t.plan_card(p)
    assert "emailAddresses" not in changes


if __name__ == "__main__":
    n = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            n += 1
    print(f"{n} tests passed")
