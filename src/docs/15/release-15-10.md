---
title: "E.10. Release 15.10"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="release.html">Notes de version</a></span> » <span class="breadcrumb-node">Release 15.10</span><div class="supported-versions">Supported Versions: <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="release-15-11.html" title="E.9. Release 15.11">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="release.html" title="Annexe E. Notes de version">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="release-15-9.html" title="E.11. Release 15.9">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">E.9. Release 15.11 </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> E.11. Release 15.9</td></tr></table></div></div>

## E\.10\. Release 15\.10 { id="RELEASE-15-10" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="release-15-10.html#id-1.11.6.15.4">E.10.1. Migration to Version 15.10</a></span></dt><dt><span class="sect2"><a href="release-15-10.html#id-1.11.6.15.5">E.10.2. Changes</a></span></dt></dl></div><p><strong>Release date: </strong>2024-11-21</p><p>
   This release contains a few fixes from 15.9.
   For information about new features in major release 15, see
   <a class="xref" href="release-15.html" title="E.20. Release 15">Section E.20</a>.
  </p></div>

### E\.10\.1\. Migration to Version 15\.10 { id="id-1.11.6.15.4" }

<div class="pgContent"><p>
    A dump/restore is not required for those running 15.X.
   </p><p>
    However, if you are upgrading from a version earlier than 15.9,
    see <a class="xref" href="release-15-9.html" title="E.11. Release 15.9">Section E.11</a>.
   </p></div>

### E\.10\.2\. Changes { id="id-1.11.6.15.5" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Repair ABI break for extensions that work with
      struct <code class="structname">ResultRelInfo</code> (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/17db248f3" target="_top">§</a>
     </p><p>
      Last week's minor releases unintentionally broke binary
      compatibility with <span class="application">timescaledb</span> and
      several other extensions.  Restore the affected structure to its
      previous size, so that such extensions need not be rebuilt.
     </p></li><li class="listitem"><p>
      Restore functionality of <code class="command">ALTER {ROLE|DATABASE} SET
      role</code> (Tom Lane, Noah Misch)
      <a class="ulink" href="https://postgr.es/c/edf80895f" target="_top">§</a>
     </p><p>
      The fix for CVE-2024-10978 accidentally caused settings
      for <code class="varname">role</code> to not be applied if they come from
      non-interactive sources, including previous <code class="command">ALTER
      {ROLE|DATABASE}</code> commands and
      the <code class="varname">PGOPTIONS</code> environment variable.
     </p></li><li class="listitem"><p>
      Fix cases where a logical replication
      slot's <code class="structfield">restart_lsn</code> could go backwards
      (Masahiko Sawada)
      <a class="ulink" href="https://postgr.es/c/91771b3fb" target="_top">§</a>
     </p><p>
      Previously, restarting logical replication could sometimes cause the
      slot's restart point to be recomputed as an older value than had
      previously been advertised
      in <code class="structname">pg_replication_slots</code>.  This is bad,
      since for example WAL files might have been removed on the basis of
      the later <code class="structfield">restart_lsn</code> value, in which
      case replication would fail to restart.
     </p></li><li class="listitem"><p>
      Avoid deleting still-needed WAL files
      during <span class="application">pg_rewind</span>
      (Polina Bungina, Alexander Kukushkin)
      <a class="ulink" href="https://postgr.es/c/e28cf2fbc" target="_top">§</a>
     </p><p>
      Previously, in unlucky cases, it was possible
      for <span class="application">pg_rewind</span> to remove important WAL
      files from the rewound demoted primary.  In particular this happens
      if those files have been marked for archival (i.e.,
      their <code class="filename">.ready</code> files were created) but not yet
      archived.  Then the newly promoted node no longer has such files
      because of them having been recycled, but likely they are needed
      for recovery in the demoted node.
      If <span class="application">pg_rewind</span> removes them, recovery is
      not possible anymore.
     </p></li><li class="listitem"><p>
      Fix race conditions associated with dropping shared statistics
      entries (Kyotaro Horiguchi, Michael Paquier)
      <a class="ulink" href="https://postgr.es/c/154c5b42a" target="_top">§</a>
     </p><p>
      These bugs could lead to loss of statistics data, assertion
      failures, or <span class="quote">« <span class="quote">can only drop stats once</span> »</span> errors.
     </p></li><li class="listitem"><p>
      Count index scans in <code class="filename">contrib/bloom</code> indexes in
      the statistics views, such as the
      <code class="structname">pg_stat_user_indexes</code>.<code class="structfield">idx_scan</code>
      counter (Masahiro Ikeda)
      <a class="ulink" href="https://postgr.es/c/16a2bb079" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Fix crash when checking to see if an index's opclass options have
      changed (Alexander Korotkov)
      <a class="ulink" href="https://postgr.es/c/713b8546a" target="_top">§</a>
     </p><p>
      Some forms of <code class="command">ALTER TABLE</code> would fail if the
      table has an index with non-default operator class options.
     </p></li><li class="listitem"><p>
      Avoid assertion failure caused by disconnected NFA sub-graphs in
      regular expression parsing (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/2496c3f6f" target="_top">§</a>
     </p><p>
      This bug does not appear to have any visible consequences in
      non-assert builds.
     </p></li></ul></div></div>
