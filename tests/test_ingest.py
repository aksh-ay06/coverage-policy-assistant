from coverage_assistant.ingest import clean_html


def test_double_escaped_html_is_unescaped_and_stripped():
    raw = "&lt;p&gt;&lt;strong&gt;A. General&lt;&sol;strong&gt;&lt;&sol;p&gt;\n&lt;p&gt;Acupuncture is covered.&lt;&sol;p&gt;"
    assert clean_html(raw) == "A. General\n\nAcupuncture is covered."


def test_list_items_become_bullets():
    raw = "&lt;ul&gt;&lt;li&gt;Lasting 12 weeks&lt;&sol;li&gt;&lt;li&gt;not associated with surgery&lt;&sol;li&gt;&lt;&sol;ul&gt;"
    out = clean_html(raw)
    assert "- Lasting 12 weeks" in out
    assert "- not associated with surgery" in out


def test_entities_inside_text_survive():
    assert clean_html("&lt;p&gt;42 CFR &amp;#167; 410.26&lt;/p&gt;") == "42 CFR § 410.26"


def test_empty_and_none():
    assert clean_html(None) == ""
    assert clean_html("") == ""
