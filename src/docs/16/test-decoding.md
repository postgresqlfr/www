<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.45. test_decoding -- module d'exemple et de test pour le décodage logique des journaux de transactions en SQL</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tcn.html" title="F.44. tcn -- une fonction trigger pour notifier les processus en écoute de modifications sur le contenu de la table" /><link rel="next" href="tsm-system-rows.html" title="F.46. tsm_system_rows -- méthode d'échantillonnage SYSTEM_ROWS pour TABLESAMPLE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">test_decoding  --  module d'exemple et de test pour le décodage
  logique des journaux de transactions en SQL</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tcn.html" title="F.44. tcn  --  une fonction trigger pour notifier les processus en écoute&#10;  de modifications sur le contenu de la table">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tsm-system-rows.html" title="F.46. tsm_system_rows  -- &#10;  méthode d'échantillonnage SYSTEM_ROWS pour&#10;  TABLESAMPLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.44. tcn  --  une fonction trigger pour notifier les processus en écoute
  de modifications sur le contenu de la table </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.46. tsm_system_rows  -- 
  méthode d'échantillonnage <code class="literal">SYSTEM_ROWS</code> pour
  <code class="literal">TABLESAMPLE</code></td></tr></table></div><div class="sect1" id="TEST-DECODING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.45. test_decoding  --  module d'exemple et de test pour le décodage
  logique des journaux de transactions en SQL <a href="#TEST-DECODING" class="id_link">#</a></h2></div></div></div><a id="id-1.11.7.56.2" class="indexterm"></a><p>
  <code class="filename">test_decoding</code> est un exemple de plugin de sortie pour le
  décodage logique.  Il ne fait rien de particulièrement utile, mais peut
  servir de point de départ pour créer votre propre plugin de sortie.
 </p><p>
  <code class="filename">test_decoding</code> reçoit les journaux de transactions à
  travers les mécanismes de décodage logique, et les décode sous forme de
  représentation au format texte des opérations effectuées.
 </p><p>
  La sortie typique de ce plugin, utilisé sur l'interface de décodage logique
  SQL, serait :

  </p><pre class="programlisting">
postgres=# SELECT * FROM pg_logical_slot_get_changes('test_slot', NULL, NULL, 'include-xids', '0');
   lsn     | xid |                       data
-----------+-----+--------------------------------------------------
 0/16D30F8 | 691 | BEGIN
 0/16D32A0 | 691 | table public.data: INSERT: id[int4]:2 data[text]:'arg'
 0/16D32A0 | 691 | table public.data: INSERT: id[int4]:3 data[text]:'demo'
 0/16D32A0 | 691 | COMMIT
 0/16D32D8 | 692 | BEGIN
 0/16D3398 | 692 | table public.data: DELETE: id[int4]:2
 0/16D3398 | 692 | table public.data: DELETE: id[int4]:3
 0/16D3398 | 692 | COMMIT
(8 rows)
  </pre><p>
 </p><p>
  Nous pouvons aussi obtenir les changements de transactions en cours. La
  sortie ressemblerait typiquement à ceci :

 </p><pre class="programlisting">
postgres[33712]=#* SELECT * FROM pg_logical_slot_get_changes('test_slot', NULL, NULL, 'stream-changes', '1');
    lsn    | xid |                       data
-----------+-----+--------------------------------------------------
 0/16B21F8 | 503 | opening a streamed block for transaction TXN 503
 0/16B21F8 | 503 | streaming change for TXN 503
 0/16B2300 | 503 | streaming change for TXN 503
 0/16B2408 | 503 | streaming change for TXN 503
 0/16BEBA0 | 503 | closing a streamed block for transaction TXN 503
 0/16B21F8 | 503 | opening a streamed block for transaction TXN 503
 0/16BECA8 | 503 | streaming change for TXN 503
 0/16BEDB0 | 503 | streaming change for TXN 503
 0/16BEEB8 | 503 | streaming change for TXN 503
 0/16BEBA0 | 503 | closing a streamed block for transaction TXN 503
(10 rows)
 </pre><p>
  </p></div></div></body></html>