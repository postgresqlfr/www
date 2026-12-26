<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.17. Fonctions de manipulation de séquence</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-json.html" title="9.16. Fonctions et opérateurs JSON" /><link rel="next" href="functions-conditional.html" title="9.18. Expressions conditionnelles" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions de manipulation de séquence</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-json.html" title="9.16. Fonctions et opérateurs JSON">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-conditional.html" title="9.18. Expressions conditionnelles">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.16. Fonctions et opérateurs JSON </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.18. Expressions conditionnelles</td></tr></table></div><div class="sect1" id="FUNCTIONS-SEQUENCE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.17. Fonctions de manipulation de séquence <a href="#FUNCTIONS-SEQUENCE" class="id_link">#</a></h2></div></div></div><a id="id-1.5.8.23.2" class="indexterm"></a><p>
 Cette section décrit les fonctions pour opérer sur des <em class="firstterm">objets
  séquence</em>, aussi appelés des générateurs de séquence ou plus
 simplement séquences. Les objets séquence sont des tables spéciales à une
 ligne créées avec l'ordre <a class="xref" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="refentrytitle">CREATE SEQUENCE</span></a>. Les objets
 séquence sont habituellement utilisés pour générer des identifiants uniques
 pour les lignes d'une table. Les fonctions pour séquence, listées dans
 <a class="xref" href="functions-sequence.html#FUNCTIONS-SEQUENCE-TABLE" title="Tableau 9.52. Fonctions pour séquence">Tableau 9.52</a>, fournissent des méthodes
 simples, sûres pour la concurrence d'utilisateur, permettent d'obtenir des
 valeurs successives de séquence à partir d'objets séquence.
</p><div class="table" id="FUNCTIONS-SEQUENCE-TABLE"><p class="title"><strong>Tableau 9.52. Fonctions pour séquence</strong></p><div class="table-contents"><table class="table" summary="Fonctions pour séquence" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.23.4.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">nextval</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Avance l'objet séquence à sa prochaine valeur et renvoie cette valeur.
      Ceci est fait de façon atomique : même si plusieurs sessions
      exécutent <code class="function">nextval</code> en même temps, chacune recevra
      une valeur distincte de séquence. Si l'objet séquence a été créé avec
      les paramètres par défaut, les appels successifs à
      <code class="function">nextval</code> renverront les valeurs successives en
      partant de 1. D'autres comportements peuvent être obtenus en utilisant
      les paramètres appropriés dans la commande <a class="xref" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="refentrytitle">CREATE SEQUENCE</span></a>.
     </p>
     <p>
      Cette fonction nécessite le droit <code class="literal">USAGE</code> ou
      <code class="literal">UPDATE</code> sur la séquence.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.23.4.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">setval</code> ( <code class="type">regclass</code>, <code class="type">bigint</code> [<span class="optional">, <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Configure la valeur actuelle de l'objet séquence, et en option son
      drapeau <code class="literal">is_called</code>. La syntaxe à deux paramètres
      configure le champ <code class="literal">last_value</code> à la valeur indiquée
      et configure le champ <code class="literal">is_called</code> à la valeur
      <code class="literal">true</code>, signifiant que le prochain appel à
      <code class="function">nextval</code> avancera la séquence avant de renvoyer la
      valeur. La valeur qui sera alors rapportée par
      <code class="function">currval</code> est aussi configurée à la valeur
      indiquée. Dans la syntaxe à trois paramètres,
      <code class="literal">is_called</code> peut être configuré à
      <code class="literal">true</code> ou à <code class="literal">false</code>.
      <code class="literal">true</code> a le même effet que dans la syntaxe à deux
      paramètres. S'il est configuré à <code class="literal">false</code>, le prochain
      appel à <code class="function">nextval</code> renverra exactement la valeur
      indiqué, et l'avancement de la séquence commence avec le
      <code class="function">nextval</code> suivant. De plus, la valeur renvoyée par
      <code class="function">currval</code> n'est pas modifiée dans ce cas. Par
      exemple,
      </p><pre class="programlisting">
SELECT setval('myseq', 42);           <em class="lineannotation"><span class="lineannotation">Le prochain <code class="function">nextval</code> renverra 43</span></em>
SELECT setval('myseq', 42, true);     <em class="lineannotation"><span class="lineannotation">Identique</span></em>
SELECT setval('myseq', 42, false);    <em class="lineannotation"><span class="lineannotation">Le prochain <code class="function">nextval</code> renverra 42</span></em>
      </pre><p>
      Le résultat renvoyé par <code class="function">setval</code> est simplement la
      valeur de son deuxième argument.
     </p>
     <p>
      Cette fonction nécessite le droit <code class="literal">UPDATE</code> sur la
      séquence.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.23.4.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">currval</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Renvoie la valeur la plus récemment obtenue par
      <code class="function">nextval</code> pour cette séquence dans le session
      courante. (Une erreur est renvoyée si <code class="function">nextval</code> n'a
      jamais été appelé par cette séquence dans cette session.) Comme cela
      renvoie une valeur locale à la session, la réponse est prévisible que
      d'autres sessions aient <code class="function">nextval</code> ou pas depuis que
      la session courant l'a fait.
     </p>
     <p>
      Cette fonction nécessite le droit <code class="literal">USAGE</code> ou le droit
      <code class="literal">SELECT</code> sur la séquence.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.23.4.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">lastval</code> ()
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Renvoie la valeur la plus récemment renvoyée par la fonction
      <code class="function">nextval</code> dans la session courante. Cette fonction
      est identique à <code class="function">currval</code>, sauf qu'au lieu de
      prendre le nom de la séquence en argument, elle se réfère à la
      dernière séquence utilisée avec <code class="function">nextval</code> dans la
      session courante. Une erreur est renvoyé si
      <code class="function">lastval</code> a été appelée alors que
      <code class="function">nextval</code> ne l'a pas été dans la session courante.
     </p>
     <p>
      Cette fonction nécessite le droit <code class="literal">USAGE</code> ou le droit
      <code class="literal">SELECT</code> sur la dernière séquence utilisée.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="caution"><h3 class="title">Attention</h3><p>
  Pour éviter le blocage de transactions concurrentes pour l'obtention de
  nombres provenant de la même séquence, la valeur obtenue par
  <code class="function">nextval</code> n'est pas réclamée pour une réutilisation si
  la transaction appelante s'annule après coup. Ceci signifie que des
  annulations de transaction ou des crashs de bases de données peuvent avoir
  pour conséquence des trous dans la séquence des valeurs affectées. Ceci
  peut aussi survenir sans annulation de transaction. Par exemple, un
  <code class="command">INSERT</code> avec une clause <code class="literal">ON CONFLICT</code>
  calculera la ligne à insérer, incluant tout appel nécessaire à
  <code class="function">nextval</code>, avant de détecter un conflit qui causera la
  poursuite sur la règle <code class="literal">ON CONFLICT</code>. De ce fait, les
  objets séquences de <span class="productname">PostgreSQL</span> <span class="emphasis"><em>ne
  peuvent pas être utilisés pour obtenir des séquences <span class="quote">« <span class="quote">sans
  trou</span> »</span> </em></span>.
 </p><p>
  De la même façon, les changements d'état de séquence réalisés par
  <code class="function">setval</code> sont immédiatement visibles aux autres
  transactions, et ne sont pas annulées si la transaction appelante annule ses
  modifications.
 </p><p>
  Si l'instance s'arrête brutalement avant de valider une transaction ayant
  exécuté un appel à <code class="function">nextval</code> ou
  <code class="function">setval</code>, le changement d'état de la séquence pourrait ne
  pas arriver jusqu'au stockage permanent, donc l'état de la séquence n'est
  pas certain, qu'il soit à sa valeur d'origine ou à sa nouvelle valeur après
  le redémarrage de l'instance. Ceci n'est pas grave pour l'utilisation de la
  séquence dans la base car les autres effets des transactions non valides ne
  seront pas visibles. Néanmoins, si vous souhaitez utiliser une valeur de
  séquence pour un stockage persistant hors de la base, assurez-vous que
  l'appel à <code class="function">nextval</code> soit validé avant de l'utiliser
  hors base.
 </p></div><p>
 La séquence à traiter par une fonction de séquence est indiquée par un
 argument <code class="type">regclass</code>, qui est simplement l'OID de la séquence
 dans le catalogue système <code class="structname">pg_class</code>. Vous n'avez
 pas besoin de rechercher l'OID manuellement car le convertisseur en entrée
 du type de donnée <code class="type">regclass</code> fera ce travail pour vous.
 Voir <a class="xref" href="datatype-oid.html" title="8.19. Types identifiant d'objet">Section 8.19</a> pour les détails.
</p></div></div></body></html>