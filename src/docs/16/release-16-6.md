---
title: "E.10. Release 16.6"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="release.html">Notes de version</a></span> » <span class="breadcrumb-node">Release 16.6</span><div class="supported-versions">Supported Versions: <strong>16</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="release-16-7.html" title="E.9. Release 16.7"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> E.9. Release 16.7</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="release.html" title="Annexe E. Notes de version"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/release-16-6.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="release-16-5.html" title="E.11. Release 16.5">E.11. Release 16.5 <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## E\.10\. Release 16\.6 { id="RELEASE-16-6" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="release-16-6.html#RELEASE-16-6-MIGRATION">E.10.1. Migration to Version 16.6</a></span></dt><dt><span class="sect2"><a href="release-16-6.html#RELEASE-16-6-CHANGES">E.10.2. Changes</a></span></dt></dl></div><p><strong>Release date: </strong>2024-11-21</p><p>
   This release contains a few fixes from 16.5.
   For information about new features in major release 16, see
   <a class="xref" href="release-16.html" title="E.16. Release 16">Section E.16</a>.
  </p></div>

### E\.10\.1\. Migration to Version 16\.6 { id="RELEASE-16-6-MIGRATION" }

<div class="pgContent"><p>
    A dump/restore is not required for those running 16.X.
   </p><p>
    However, if you are upgrading from a version earlier than 16.5,
    see <a class="xref" href="release-16-5.html" title="E.11. Release 16.5">Section E.11</a>.
   </p></div>

### E\.10\.2\. Changes { id="RELEASE-16-6-CHANGES" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Repair ABI break for extensions that work with
      struct <code class="structname">ResultRelInfo</code> (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/ee33d5847" target="_top">§</a>
     </p><p>
      Last week's minor releases unintentionally broke binary
      compatibility with <span class="application">timescaledb</span> and
      several other extensions.  Restore the affected structure to its
      previous size, so that such extensions need not be rebuilt.
     </p></li><li class="listitem"><p>
      Restore functionality of <code class="command">ALTER {ROLE|DATABASE} SET
      role</code> (Tom Lane, Noah Misch)
      <a class="ulink" href="https://postgr.es/c/b0918c128" target="_top">§</a>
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
      <a class="ulink" href="https://postgr.es/c/f35391133" target="_top">§</a>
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
      <a class="ulink" href="https://postgr.es/c/ea1649c35" target="_top">§</a>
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
      <a class="ulink" href="https://postgr.es/c/afa20845d" target="_top">§</a>
     </p><p>
      These bugs could lead to loss of statistics data, assertion
      failures, or <span class="quote">« <span class="quote">can only drop stats once</span> »</span> errors.
     </p></li><li class="listitem"><p>
      Count index scans in <code class="filename">contrib/bloom</code> indexes in
      the statistics views, such as the
      <code class="structname">pg_stat_user_indexes</code>.<code class="structfield">idx_scan</code>
      counter (Masahiro Ikeda)
      <a class="ulink" href="https://postgr.es/c/05aac2e83" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Fix crash when checking to see if an index's opclass options have
      changed (Alexander Korotkov)
      <a class="ulink" href="https://postgr.es/c/b242aba02" target="_top">§</a>
     </p><p>
      Some forms of <code class="command">ALTER TABLE</code> would fail if the
      table has an index with non-default operator class options.
     </p></li><li class="listitem"><p>
      Avoid assertion failure caused by disconnected NFA sub-graphs in
      regular expression parsing (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/b6312becc" target="_top">§</a>
     </p><p>
      This bug does not appear to have any visible consequences in
      non-assert builds.
     </p></li></ul></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="release-16-7.html" title="E.9. Release 16.7"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> E.9. Release 16.7</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="release.html" title="Annexe E. Notes de version"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/release-16-6.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="release-16-5.html" title="E.11. Release 16.5">E.11. Release 16.5 <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/release-16-6.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li></ul></div></div>
