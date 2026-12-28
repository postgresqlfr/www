---
title: "E.19. Release 15.1"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="release.html">Notes de version</a></span> » <span class="breadcrumb-node">Release 15.1</span><div class="supported-versions">Supported Versions: <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="release-15-2.html" title="E.18. Release 15.2"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> E.18. Release 15.2</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="release.html" title="Annexe E. Notes de version"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/release-15-1.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="release-15.html" title="E.20. Release 15">E.20. Release 15 <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## E\.19\. Release 15\.1 { id="RELEASE-15-1" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="release-15-1.html#id-1.11.6.24.4">E.19.1. Migration to Version 15.1</a></span></dt><dt><span class="sect2"><a href="release-15-1.html#id-1.11.6.24.5">E.19.2. Changes</a></span></dt></dl></div><p><strong>Release date: </strong>2022-11-10</p><p>
   This release contains a variety of fixes from 15.0.
   For information about new features in major release 15, see
   <a class="xref" href="release-15.html" title="E.20. Release 15">Section E.20</a>.
  </p></div>

### E\.19\.1\. Migration to Version 15\.1 { id="id-1.11.6.24.4" }

<div class="pgContent"><p>
    A dump/restore is not required for those running 15.X.
   </p><p>
    However, if you regularly create and drop tables exceeding 1GB,
    see the first changelog entry below.
   </p></div>

### E\.19\.2\. Changes { id="id-1.11.6.24.5" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Fix failure to remove non-first segments of large tables
      (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/5fe0ab420" target="_top">§</a>
     </p><p>
      <span class="productname">PostgreSQL</span> splits large tables into
      multiple files (normally with 1GB per file).  The logic for dropping
      a table was broken and would miss removing all but the first such
      file, in two cases: drops of temporary tables and WAL replay of
      drops of regular tables.  Applications that routinely create
      multi-gigabyte temporary tables could suffer significant disk space
      leakage.
     </p><p>
      Orphaned temporary-table files are removed during postmaster start,
      so the mere act of updating to 15.1 is sufficient to clear any
      leaked temporary-table storage.  However, if you suffered any
      database crashes while using 15.0, and there might have been
      large tables dropped just before such crashes, it's advisable
      to check the database directories for files named according to the
      pattern
      <code class="literal"><em class="replaceable"><code>NNNN</code></em>.<em class="replaceable"><code>NN</code></em></code>.
      If there is no matching file named
      just <code class="literal"><em class="replaceable"><code>NNNN</code></em></code> (without
      the <code class="literal">.<em class="replaceable"><code>NN</code></em></code> suffix), these
      files should be removed manually.
     </p></li><li class="listitem"><p>
      Fix handling of <code class="literal">DEFAULT</code> tokens that appear
      in a multi-row <code class="literal">VALUES</code> clause of an
      <code class="command">INSERT</code> on an updatable view (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/07ce67698" target="_top">§</a>
     </p><p>
      This oversight could lead to <span class="quote">« <span class="quote">cache lookup failed for
      type</span> »</span> errors, or in older branches even to crashes.
     </p></li><li class="listitem"><p>
      Disallow rules named <code class="literal">_RETURN</code> that are
      not <code class="literal">ON SELECT</code> (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/4a41a069e" target="_top">§</a>
     </p><p>
      This avoids confusion between a view's <code class="literal">ON SELECT</code>
      rule and any other rules it may have.
     </p></li><li class="listitem"><p>
      Avoid failure in <code class="command">EXPLAIN VERBOSE</code> for a query
      using <code class="literal">SEARCH BREADTH FIRST</code> with constant
      initial values (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/d4abb0bc5" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Prevent use of <code class="command">MERGE</code> on a partitioned table with
      foreign-table partitions (Álvaro Herrera)
      <a class="ulink" href="https://postgr.es/c/16d11d684" target="_top">§</a>
     </p><p>
      The case isn't supported, and previously threw an incomprehensible
      error.
     </p></li><li class="listitem"><p>
      Fix construction of per-partition foreign key constraints while
      doing <code class="command">ALTER TABLE ATTACH PARTITION</code>
      (Jehan-Guillaume de Rorthais, Álvaro Herrera)
      <a class="ulink" href="https://postgr.es/c/c301e1c0c" target="_top">§</a>
      <a class="ulink" href="https://postgr.es/c/6083132ab" target="_top">§</a>
     </p><p>
      Previously, incorrect or duplicate constraints could be constructed
      for the newly-added partition.
     </p></li><li class="listitem"><p>
      Fix planner failure with extended statistics on partitioned or
      inherited tables (Richard Guo, Justin Pryzby)
      <a class="ulink" href="https://postgr.es/c/1f1865e90" target="_top">§</a>
     </p><p>
      Some cases failed with <span class="quote">« <span class="quote">cache lookup failed for statistics
      object</span> »</span>.
     </p></li><li class="listitem"><p>
      Fix mis-ordering of WAL operations in fast insert path for GIN
      indexes (Matthias van de Meent, Zhang Mingli)
      <a class="ulink" href="https://postgr.es/c/ca4070f2b" target="_top">§</a>
     </p><p>
      This mistake is not known to have any negative consequences within
      core <span class="productname">PostgreSQL</span>, but it did cause issues
      for some extensions.
     </p></li><li class="listitem"><p>
      Fix bugs in logical decoding when replay starts from a point
      between the beginning of a transaction and the beginning of its
      subtransaction (Masahiko Sawada, Kuroda Hayato)
      <a class="ulink" href="https://postgr.es/c/64ff0fe4e" target="_top">§</a>
      <a class="ulink" href="https://postgr.es/c/343afa967" target="_top">§</a>
     </p><p>
      These errors could lead to assertion failures in debug builds, and
      otherwise to memory leaks.
     </p></li><li class="listitem"><p>
      Accept interrupts in more places during logical decoding (Amit
      Kapila, Masahiko Sawada)
      <a class="ulink" href="https://postgr.es/c/10eaa9750" target="_top">§</a>
      <a class="ulink" href="https://postgr.es/c/42681dffa" target="_top">§</a>
     </p><p>
      This ameliorates problems with slow shutdown of replication workers.
     </p></li><li class="listitem"><p>
      Prevent attempts to replicate into a foreign-table partition in
      replication workers (Shi Yu, Tom Lane)
      <a class="ulink" href="https://postgr.es/c/414d29a82" target="_top">§</a>
     </p><p>
      Although partitioned tables can have foreign tables as partitions,
      replicating into such a partition isn't currently supported.
      The logical replication worker process would crash if it was
      attempted.  Now, an error is thrown.
     </p></li><li class="listitem"><p>
      Avoid crash after function syntax error in replication workers
      (Maxim Orlov, Anton Melnikov, Masahiko Sawada, Tom Lane)
      <a class="ulink" href="https://postgr.es/c/f2dc7f9e3" target="_top">§</a>
     </p><p>
      If a syntax error occurred in a SQL-language or PL/pgSQL-language
      <code class="command">CREATE FUNCTION</code> or <code class="command">DO</code> command
      executed in a logical replication worker, the worker process would
      crash with a null pointer dereference or assertion failure.
     </p></li><li class="listitem"><p>
      Avoid double call of the shutdown callback of an archiver module
      (Nathan Bossart, Bharath Rupireddy)
      <a class="ulink" href="https://postgr.es/c/5d2a47a29" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Add plan-time check for attempted access to a table that has no
      table access method (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/2e3326929" target="_top">§</a>
     </p><p>
      This prevents a crash in some catalog-corruption scenarios, for
      example use of a view whose <code class="literal">ON SELECT</code> rule is
      missing.
     </p></li><li class="listitem"><p>
      Prevent postmaster crash when shared-memory state is corrupted
      (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/e7b4ff327" target="_top">§</a>
     </p><p>
      The postmaster process is supposed to survive and initiate a
      database restart if shared memory becomes corrupted, but one
      bit of code was being insufficiently cautious about that.
     </p></li><li class="listitem"><p>
      In <span class="application">libpq</span>, handle single-row mode
      correctly when pipelining (Denis Laxalde)
      <a class="ulink" href="https://postgr.es/c/27ca0bce5" target="_top">§</a>
     </p><p>
      The single-row flag was not reset at the correct time if pipeline
      mode was also active.
     </p></li><li class="listitem"><p>
      Fix <span class="application">psql</span>'s exit status when a
      command-line query is canceled (Peter Eisentraut)
      <a class="ulink" href="https://postgr.es/c/4a6de748d" target="_top">§</a>
     </p><p>
      <code class="literal">psql -c <em class="replaceable"><code>query</code></em></code> would
      exit successfully if the query was canceled.  Fix it to exit with
      nonzero status, as in other error cases.
     </p></li><li class="listitem"><p>
      Allow cross-platform tablespace relocation
      in <span class="application">pg_basebackup</span> (Robert Haas)
      <a class="ulink" href="https://postgr.es/c/5c013e620" target="_top">§</a>
     </p><p>
      Allow the remote path in <code class="option">--tablespace-mapping</code> to be
      either a Unix-style or Windows-style absolute path, since the source
      server could be on a different OS than the local system.
     </p></li><li class="listitem"><p>
      Fix <span class="application">pg_dump</span>'s failure to dump comments
      attached to some <code class="literal">CHECK</code> constraints (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/0eede9625" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Fix <code class="command">CREATE DATABASE</code> to allow
      its <code class="literal">oid</code> parameter to exceed
      2<sup>31</sup> (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/2c6d43650" target="_top">§</a>
     </p><p>
      This oversight prevented <span class="application">pg_upgrade</span> from
      succeeding when the source installation contained databases with
      OIDs larger than that.
     </p></li><li class="listitem"><p>
      In <span class="application">pg_stat_statements</span>, fix access to
      already-freed memory (zhaoqigui)
      <a class="ulink" href="https://postgr.es/c/8b0a5cf3f" target="_top">§</a>
     </p><p>
      This occurred if <span class="application">pg_stat_statements</span>
      tracked a <code class="command">ROLLBACK</code> command issued via extended
      query protocol.  In debug builds it consistently led to an assertion
      failure.  In production builds there would often be no visible ill
      effect; but if the freed memory had already been reused, the likely
      result would be to store garbage for the query string.
     </p></li><li class="listitem"><p>
      Fix incompatibilities with LLVM 15 (Thomas Munro, Andres Freund)
      <a class="ulink" href="https://postgr.es/c/af64846e1" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Allow use of <code class="function">__sync_lock_test_and_set()</code> for
      spinlocks on any machine (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/a5737e765" target="_top">§</a>
     </p><p>
      This eases porting to new machine architectures, at least if you're
      using a compiler that supports this GCC builtin function.
     </p></li><li class="listitem"><p>
      Rename symbol <code class="literal">REF</code> to <code class="literal">REF_P</code> to
      avoid compile failure on recent macOS (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/24c4c2617" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Avoid using <code class="function">sprintf</code>, to avoid compile-time
      deprecation warnings (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/bd4b2926e" target="_top">§</a>
     </p></li><li class="listitem"><p>
      Update time zone data files to <span class="application">tzdata</span>
      release 2022f for DST law changes in Chile, Fiji, Iran, Jordan,
      Mexico, Palestine, and Syria, plus historical corrections for Chile,
      Crimea, Iran, and Mexico. (Tom Lane)
      <a class="ulink" href="https://postgr.es/c/c3d16eb3d" target="_top">§</a>
     </p><p>
      Also, the Europe/Kiev zone has been renamed to Europe/Kyiv.
      Also, the following zones have been merged into nearby,
      more-populous zones whose clocks have agreed with them since 1970:
      Antarctica/Vostok, Asia/Brunei,
      Asia/Kuala_Lumpur, Atlantic/Reykjavik, Europe/Amsterdam,
      Europe/Copenhagen, Europe/Luxembourg, Europe/Monaco, Europe/Oslo,
      Europe/Stockholm, Indian/Christmas, Indian/Cocos, Indian/Kerguelen,
      Indian/Mahe, Indian/Reunion, Pacific/Chuuk, Pacific/Funafuti,
      Pacific/Majuro, Pacific/Pohnpei, Pacific/Wake and Pacific/Wallis.
      (This indirectly affects zones that were already links to one of
      these: Arctic/Longyearbyen, Atlantic/Jan_Mayen, Iceland,
      Pacific/Ponape, Pacific/Truk, and Pacific/Yap.)  America/Nipigon,
      America/Rainy_River, America/Thunder_Bay, Europe/Uzhgorod, and
      Europe/Zaporozhye were also merged into nearby zones after
      discovering that their claimed post-1970 differences from those
      zones seem to have been errors.
      In all these cases, the previous zone name remains as an alias;
      but the actual data is that of the zone that was merged into.
     </p><p>
      These zone mergers result in loss of pre-1970 timezone history for
      the merged zones, which may be troublesome for applications
      expecting consistency of <code class="type">timestamptz</code> display.  As an
      example, the stored value <code class="literal">1944-06-01 12:00 UTC</code>
      would previously display as <code class="literal">1944-06-01
      13:00:00+01</code> if the Europe/Stockholm zone is selected, but
      now it will read out as <code class="literal">1944-06-01 14:00:00+02</code>.
     </p><p>
      It is possible to build the time zone data files with options that
      will restore the older zone data, but that choice also inserts a lot
      of other old (and typically poorly-attested) zone data, resulting in
      more total changes from the previous release than accepting these
      upstream changes does.  <span class="productname">PostgreSQL</span> has
      chosen to ship the <span class="productname">tzdb</span> data
      as-recommended, and so far as we are aware most major operating
      system distributions are doing likewise.  However, if these changes
      cause significant problems for your application, a possible solution
      is to install a local build of the time zone data files using
      <span class="productname">tzdb</span>'s backwards-compatibility options
      (see their <code class="literal">PACKRATDATA</code>
      and <code class="literal">PACKRATLIST</code> options).
     </p></li></ul></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="release-15-2.html" title="E.18. Release 15.2"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> E.18. Release 15.2</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="release.html" title="Annexe E. Notes de version"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/release-15-1.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="release-15.html" title="E.20. Release 15">E.20. Release 15 <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/release-15-1.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li></ul></div></div>
