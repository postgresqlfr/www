<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 60. Écrire une méthode d'échantillonnage de table</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="fdw-row-locking.html" title="59.5. Le verrouillage de ligne dans les wrappers de données distantes" /><link rel="next" href="tablesample-support-functions.html" title="60.1. Fonctions de support d'une méthode d'échantillonnage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Écrire une méthode d'échantillonnage de table</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="fdw-row-locking.html" title="59.5. Le verrouillage de ligne dans les wrappers de données distantes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tablesample-support-functions.html" title="60.1. Fonctions de support d'une méthode d'échantillonnage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">59.5. Le verrouillage de ligne dans les wrappers de données distantes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 60.1. Fonctions de support d'une méthode d'échantillonnage</td></tr></table></div><div class="chapter" id="TABLESAMPLE-METHOD"><div class="titlepage"><div><div><h2 class="title">Chapitre 60. Écrire une méthode d'échantillonnage de table</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="tablesample-support-functions.html">60.1. Fonctions de support d'une méthode d'échantillonnage</a></span></dt></dl></div><a id="id-1.10.11.2" class="indexterm"></a><a id="id-1.10.11.3" class="indexterm"></a><p>
  L'implémentation de la clause <code class="literal">TABLESAMPLE</code> de
  <span class="productname">PostgreSQL</span> supporte l'utilisation de
  méthodes personnalisées d'échantillonnage de table, en plus des
  méthodes <code class="literal">BERNOULLI</code> et <code class="literal">SYSTEM</code>
  qui sont requises par le standard SQL. La méthode d'échantillonnage
  détermine les lignes de la table sélectionnées lorsque
  la clause <code class="literal">TABLESAMPLE</code> est utilisée.
 </p><p>
  Au niveau SQL, une méthode d'échantillonnage de table est représentée
  par une simple fonction, classiquement implémentée en C, et qui a
  la signature suivante :
  </p><pre class="programlisting">
method_name(internal) RETURNS tsm_handler
  </pre><p>
  Le nom de la fonction est le même que le nom de la méthode
  apparaissant dans la clause <code class="literal">TABLESAMPLE</code>. L'argument
  <code class="type">internal</code> est factice (il a toujours une valeur de
  zéro) qui sert uniquement à interdire que cette fonction soit
  appelée directement à partir d'une commande SQL. Le résultat
  de cette fonction doit être une structure allouée avec palloc
  de type <code class="type">TsmRoutine</code>, qui contient des pointeurs de
  fonction supportant la méthode d'échantillonnage. Ces fonctions
  sont des fonctions C pleines et entières qui ne sont ni visibles ni
  appellables au niveau SQL. Les fonctions de support sont décrites
  dans le <a class="xref" href="tablesample-support-functions.html" title="60.1. Fonctions de support d'une méthode d'échantillonnage">Section 60.1</a>.
 </p><p>
  En plus des pointeurs de fonction, la structure <code class="type">TsmRoutine</code>
  doit fournir ces champs additionnels :
 </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">List *parameterTypes</code></span></dt><dd><p>
     Il s'agit d'une liste d'OID contenant les OID des types de
     données du ou des paramètre(s) qui seront acceptés par la
     clause <code class="literal">TABLESAMPLE</code> lorsque cette méthode
     d'échantillonnage sera utilisée. Par exemple, pour les méthodes
     incluses, cette liste contient un simple élément avec la valeur
     <code class="literal">FLOAT4OID</code>, qui représente le pourcentage
     d'échantillonnage. Les méthodes d'échantillonnage personnalisées
     peuvent avoir des paramètres en plus ou différents.
    </p></dd><dt><span class="term"><code class="literal">bool repeatable_across_queries</code></span></dt><dd><p>
     Si <code class="literal">true</code>, la méthode d'échantillonnage
     peut renvoyer des échantillons identiques pour des requêtes
     successives, si les mêmes paramètres et la valeur de graine de la
     clause <code class="literal">REPEATABLE</code> sont fournis à chaque fois et
     que le contenu de la table n'a pas changé. Lorsque positionné à
     <code class="literal">false</code>, la clause <code class="literal">REPEATABLE</code>
     n'est pas acceptée comme valable pour la méthode
     d'échantillonnage.
    </p></dd><dt><span class="term"><code class="literal">bool repeatable_across_scans</code></span></dt><dd><p>
     Si <code class="literal">true</code>, la méthode d'échantillonnage peut
     renvoyer des échantillons identiques pour des parcours successifs
     dans la même requête (en supposant des paramètres, une graine
     et une image de la base inchangés). Lorsque positionné à
     <code class="literal">false</code>, le planificateur ne sélectionnera pas
     des plans qui requièrent de parcourir la table échantillonnée
     plus d'une fois, dans la mesure où ceci pourrait entraîner des
     résultats de sortie incohérents.
    </p></dd></dl></div><p>
  La structure <code class="type">TsmRoutine</code> est déclarée dans le
  fichier <code class="filename">src/include/access/tsmapi.h</code>, auquel il
  convient de se référer pour des détails supplémentaires.
 </p><p>
  Les méthodes d'échantillonnage de table incluses dans
  la distribution standard sont de bonnes références
  pour écrire la vôtre. Jeter un œil dans le répertoire
  <code class="filename">src/backend/access/tablesample</code> de l'arbre
  des sources pour les méthodes incluses, et dans le répertoire
  <code class="filename">contrib</code> pour des méthodes additionnelles.
 </p></div></div></body></html>