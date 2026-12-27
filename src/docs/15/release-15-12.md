---
title: "E.8. Release 15.12"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="release.html">Notes de version</a></span> » <span class="breadcrumb-node">Release 15.12</span><div class="supported-versions">Supported Versions: <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="release-15-13.html" title="E.7. Release 15.13">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="release.html" title="Annexe E. Notes de version">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="release-15-11.html" title="E.9. Release 15.11">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">E.7. Release 15.13 </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> E.9. Release 15.11</td></tr></table></div></div>

## E\.8\. Release 15\.12 { id="RELEASE-15-12" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="release-15-12.html#id-1.11.6.13.4">E.8.1. Migration to Version 15.12</a></span></dt><dt><span class="sect2"><a href="release-15-12.html#id-1.11.6.13.5">E.8.2. Changes</a></span></dt></dl></div><p><strong>Release date: </strong>2025-02-20</p><p>
   This release contains a few fixes from 15.11.
   For information about new features in major release 15, see
   <a class="xref" href="release-15.html" title="E.20. Release 15">Section E.20</a>.
  </p></div>

### E\.8\.1\. Migration to Version 15\.12 { id="id-1.11.6.13.4" }

<div class="pgContent"><p>
    A dump/restore is not required for those running 15.X.
   </p><p>
    However, if you are upgrading from a version earlier than 15.9,
    see <a class="xref" href="release-15-9.html" title="E.11. Release 15.9">Section E.11</a>.
   </p></div>

### E\.8\.2\. Changes { id="id-1.11.6.13.5" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Improve behavior of <span class="application">libpq</span>'s quoting
      functions (Andres Freund, Tom Lane)
      <a class="ulink" href="https://postgr.es/c/22ffbbf24" target="_top">§</a>
      <a class="ulink" href="https://postgr.es/c/e782a63cc" target="_top">§</a>
      <a class="ulink" href="https://postgr.es/c/2226a2e26" target="_top">§</a>
     </p><p>
      The changes made for CVE-2025-1094 had one serious oversight:
      <code class="function">PQescapeLiteral()</code>
      and <code class="function">PQescapeIdentifier()</code> failed to honor their
      string length parameter, instead always reading to the input
      string's trailing null.  This resulted in including unwanted text in
      the output, if the caller intended to truncate the string via the
      length parameter.  With very bad luck it could cause a crash due to
      reading off the end of memory.
     </p><p>
      In addition, modify all these quoting functions so that when invalid
      encoding is detected, an invalid sequence is substituted for just
      the first byte of the presumed character, not all of it.  This
      reduces the risk of problems if a calling application performs
      additional processing on the quoted string.
     </p></li></ul></div></div>
