---
name: Add resource
about: Add a resource to the registry
title: ''
labels: ''
assignees: ''

---

<!---
Thanks for your interest in adding a resource (most likely a HATS catalog)
to the LINCC Frameworks-hosted IVOA registry!

Someone on the LINCC Frameworks team may ask follow-up questions via this issue,
or might create a pull request which, once merged, will add the resource
to registry.lsdb.io.

Please fill in as much information as you can, to improve the resource entry.

Some fields in the registry resource can be populated from loading the 
HATS catalog, so you don't have to provide them here.

We currently only support adding registry entries if the data is world-public, 
both for data rights and access.
-->

**Required**

<!---
Every resource will have a unique identifier that looks like:

    ivo://data.lsdb/uw/2mass_psc

* First term `ivo://data.lsdb/` will not change - this comes from this registry
* Middle term short location `uw` can be a location or provider. 
  If you're publishing many catalogs with us, try to keep this the same for all catalogs.
* Last term is a short name of the catalog. Limit this to 16 characters, and make it unique within your provider.
-->

Short Location:

Short name: 

Access URL: 

**Data description**

Name:
<!---
You're not limited to 16 characters here, so you can include e.g. telescope, 
data release, years, or other modifiers.
-->

Description: 
<!---
Provide a few-sentence description. Users will see this in registry search.
-->

Reference URL: 
<!---
A paper or other resource where folks can learn more
-->

Wavebands:
<!---
Optional.
The observation regime of the data.
One of “Radio”, “Millimeter”, “Infrared”, “Optical”, “UV”, “EUV”, “X-ray”, “Gamma-ray”
This *should* also be reflected in the `obs_regime` property in your HATS catalog.-->
