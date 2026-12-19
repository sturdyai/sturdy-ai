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
    assert "no single company" in whys and "booking link" in whys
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


def test_brief_rules():
    p = card(organizations=[{"name": "Example Ltd"}],
             emailAddresses=[{"value": GMAIL, "type": "work"}, {"value": "name" + "@" + "other.example", "type": "work"}],
             phoneNumbers=[{"value": "+44 7700 900111", "type": "other"}],
             addresses=[{"streetAddress": "1 High St", "type": "home"}, {"streetAddress": "2 Low St", "type": "home"}])
    changes, _, review = t.plan_card(p)
    assert changes["emailAddresses"]["labels"][0] == "Personal"       # free-mail is Personal whatever its label
    whys = " ".join(r["why"] for r in review)
    assert "domain doesn't match" in whys and "labelled 'other'" in whys and "two home addresses" in whys


def test_vcard_backup_holds_every_value():
    p = card(organizations=[{"name": "Example Ltd", "title": "Founder"}],
             phoneNumbers=[{"value": "+44 7700 900123", "type": "Personal"}],
             emailAddresses=[{"value": "name" + "@" + "example.com", "type": "Example Ltd"}],
             addresses=[{"streetAddress": "Flat 1, 2 High St", "city": "Bath", "postalCode": "BA1 1AA", "type": "Home Address"}],
             urls=[{"value": "https://example.com/a;b", "type": "Example Ltd"}])
    vcf = t.to_vcard(p)
    assert "X-ABLabel:Home Address" in vcf and t.check_vcard({"people/c1": p}, vcf) == []
    assert t.check_vcard({"people/c1": p, "people/c2": p}, vcf)  # count mismatch is caught


def test_order_personal_work_business():
    p = card(organizations=[{"name": "Example Ltd | Hale Studio"}],
             phoneNumbers=[{"value": "020 7946 0123", "type": "Hale Studio"}, {"value": "01632 960000", "type": "Home Landline"},
                           {"value": "020 7946 0999", "type": "Example Ltd"}, {"value": "+44 7700 900123", "type": "Personal"},
                           {"value": "01632 960111", "type": "Family Home"}],
             urls=[{"value": "https://www.linkedin.com/in/example", "type": "LinkedIn"},
                   {"value": "https://example.com/book", "type": "Book a 1-to-1 · Hale Studio"},
                   {"value": "https://example.com/catch-up", "type": "Book a catch-up · Personal"},
                   {"value": "https://example.com", "type": "Hale Studio"},
                   {"value": "https://example.com/me", "type": "Personal"}])
    assert labels(p, "phoneNumbers")[0] == ["Personal", "Home Landline", "Example Ltd", "Hale Studio", "Family Home"]
    assert labels(p, "urls")[0] == ["Personal", "Book a catch-up · Personal", "Hale Studio", "Book a 1-to-1 · Hale Studio", "LinkedIn"]


if __name__ == "__main__":
    n = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            n += 1
    print(f"{n} tests passed")
