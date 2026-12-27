---
title: "E.8. Release 17.4"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="release.html">Notes de version</a></span> » <span class="breadcrumb-node">Release 17.4</span><div class="supported-versions">Supported Versions: <strong>17</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="release-17-5.html" title="E.7. Release 17.5">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="release.html" title="Annexe E. Notes de version">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="release-17-3.html" title="E.9. Release 17.3">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">E.7. Release 17.5 </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> E.9. Release 17.3</td></tr></table></div></div>

## E\.8\. Release 17\.4 { id="RELEASE-17-4" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="release-17-4.html#RELEASE-17-4-MIGRATION">E.8.1. Migration to Version 17.4</a></span></dt><dt><span class="sect2"><a href="release-17-4.html#RELEASE-17-4-CHANGES">E.8.2. Changes</a></span></dt></dl></div><p><strong>Release date: </strong>2025-02-20</p><p>
   This release contains a few fixes from 17.3.
   For information about new features in major release 17, see
   <a class="xref" href="release-17.html" title="E.12. Release 17">Section E.12</a>.
  </p></div>

### E\.8\.1\. Migration to Version 17\.4 { id="RELEASE-17-4-MIGRATION" }

<div class="pgContent"><p>
    A dump/restore is not required for those running 17.X.
   </p><p>
    However, if you are upgrading from a version earlier than 17.1,
    see <a class="xref" href="release-17-1.html" title="E.11. Release 17.1">Section E.11</a>.
   </p></div>

### E\.8\.2\. Changes { id="RELEASE-17-4-CHANGES" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Improve behavior of <span class="application">libpq</span>'s quoting
      functions (Andres Freund, Tom Lane)
      <a class="ulink" href="https://postgr.es/c/a92db3d02" target="_top">§</a>
      <a class="ulink" href="https://postgr.es/c/3abe6e04c" target="_top">§</a>
      <a class="ulink" href="https://postgr.es/c/3977bd298" target="_top">§</a>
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
     </p></li><li class="listitem"><p>
      Fix small memory leak
      in <span class="application">pg_createsubscriber</span> (Ranier Vilela)
      <a class="ulink" href="https://postgr.es/c/ff6d9cfcb" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Fix meson build system to correctly detect availability of
      the <code class="filename">bsd_auth.h</code> system header
      (Nazir Bilal Yavuz)
      <a class="ulink" href="https://postgr.es/c/c9a1d2135" target="_top">§</a>
     </p></li></ul></div></div>
