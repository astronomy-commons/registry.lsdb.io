"""Check that a publishing registry is up and serving valid responses from the 6
expected verb endpoints.

# Lists all the available verbs
https://registry.lsdb.io/registry

# Accessing each verb (status OK)
https://registry.lsdb.io/registry?verb=Identify
https://registry.lsdb.io/registry?verb=ListMetadataFormats
https://registry.lsdb.io/registry?verb=GetRecord&identifier=ivo://data.lsdb/uw/2mass_psc&metadataPrefix=ivo_vor
https://registry.lsdb.io/registry?verb=ListSets
https://registry.lsdb.io/registry?verb=ListRecords&metadataPrefix=ivo_vor
https://registry.lsdb.io/registry?verb=ListIdentifiers&metadataPrefix=ivo_vor
"""

import sys
from xml.etree import ElementTree

import requests


def _get_xml_response(url):
    response = requests.request("GET", url)
    status_code = response.status_code
    if status_code != 200:
        raise ValueError(f"Expected 200 status for {url}")

    try:
        root = ElementTree.fromstring(response.text)
        return root
    except Exception as e:
        print(response.text)
        e.add_note(f"While reading {url}")
        raise


def _expect_success_xml(url, verb):
    print("+ Expecting an XML response with no errors: ", url)

    root = _get_xml_response(url)
    verb_response = root[-1]
    assert verb_response.tag.endswith(verb)


def _expect_error_xml(url, error_code):
    print(f"+ Expecting an XML response with embedded error {error_code}: {url}")

    root = _get_xml_response(url)
    error = root[-1]
    assert error.tag.endswith("error")
    assert error.attrib["code"] == error_code


def _run(base_url):
    _expect_error_xml(base_url, "badVerb")
    _expect_success_xml(base_url + "?verb=Identify", "Identify")
    _expect_success_xml(base_url + "?verb=ListMetadataFormats", "ListMetadataFormats")
    _expect_success_xml(
        base_url + "?verb=GetRecord&identifier=ivo://data.lsdb/uw/2mass_psc&metadataPrefix=ivo_vor",
        "GetRecord",
    )
    _expect_error_xml(base_url + "?verb=GetRecord", "badArgument")  # missing additional parameters
    _expect_success_xml(base_url + "?verb=ListSets", "ListSets")
    _expect_success_xml(base_url + "?verb=ListRecords&metadataPrefix=ivo_vor", "ListRecords")
    _expect_success_xml(base_url + "?verb=ListIdentifiers&metadataPrefix=ivo_vor", "ListIdentifiers")


if __name__ == "__main__":
    try:
        _run("https://registry.lsdb.io/registry")
    except Exception as e:
        sys.exit(str(e))

    print("Everything looks good!")
