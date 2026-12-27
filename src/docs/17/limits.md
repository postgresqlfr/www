---
title: "Annexe K. Limites PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-node">Limites <span class="productname">PostgreSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/limits.html">18</a> / <strong>17</strong> / <a href="../16/limits.html">16</a> / <a href="../15/limits.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-style.html" title="J.6. Guide des styles">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendixes.html" title="Partie VIII. Annexes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="acronyms.html" title="Annexe L. Acronymes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.6. Guide des styles </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Annexe L. Acronymes</td></tr></table></div></div>

## Annexe K\. Limites <span class="productname">PostgreSQL</span> { id="LIMITS" }

<div class="pgContent"><p>
  <a class="xref" href="limits.html#LIMITS-TABLE" title="Tableau K.1. Limitations de PostgreSQL">Tableau K.1</a> décrit les diverses limites dures de
  <span class="productname">PostgreSQL</span>. Cependant, les limites physiques
  telles que les limitations de performance ou l'espace disque disponible
  peuvent s'appliquer avant que des limites dures absolues soient atteintes.
 </p><div class="table" id="LIMITS-TABLE"><p class="title"><strong>Tableau K.1. Limitations de <span class="productname">PostgreSQL</span></strong></p><div class="table-contents"><table class="table" summary="Limitations de PostgreSQL" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Élément</th><th>Limite supérieure</th><th>Commentaire</th></tr></thead><tbody><tr><td>taille de la base de données</td><td>illimitée</td><td> </td></tr><tr><td>nombre de bases de données</td><td>4 294 950 911</td><td> </td></tr><tr><td>relations par base de données</td><td>1 431 650 303</td><td> </td></tr><tr><td>taille d'une relation</td><td>32 To</td><td>Avec un <code class="symbol">BLCKSZ</code> par défaut de 8192 octets</td></tr><tr><td>lignes par table</td><td>limité par le nombre de lignes qui peuvent être contenus dans 4 294 967 295 blocs</td><td> </td></tr><tr><td>colonnes par table</td><td>1600</td><td>aussi limité par la taille des lignes contenues dans un simple bloc ; voir la note ci-dessous
     </td></tr><tr><td>colonnes par ensemble de résultats</td><td>1664</td><td> </td></tr><tr><td>taille d'un champ</td><td>1 Go</td><td> </td></tr><tr><td>index par table</td><td>illimitée</td><td>limité par le nombre maximum de relations par base de données</td></tr><tr><td>colonnes par index</td><td>32</td><td>peut être augmenté en recompilant <span class="productname">PostgreSQL</span></td></tr><tr><td>clés de partition</td><td>32</td><td>peut être augmenté en recompilant <span class="productname">PostgreSQL</span></td></tr><tr><td>longueur de l'identifiant</td><td>63 octets</td><td>peut être augmenté en recompilant <span class="productname">PostgreSQL</span></td></tr><tr><td>arguments de fonction</td><td>100</td><td>peut être augmenté en recompilant <span class="productname">PostgreSQL</span></td></tr><tr><td>paramètres de requête</td><td>65 535</td><td> </td></tr></tbody></table></div></div><br class="table-break" /><p>
  Le nombre maximum de colonnes pour une table est d'autant plus réduit que la
  ligne stockée doit être contenue dans un simple bloc de 8192 octets.
  Par exemple, sans compter l'entête d'une ligne, une ligne constituée de 1600 colonnes de type
  <code class="type">int</code> consommera 6400 octets et peut être stocké dans un bloc, mais une ligne
  constituée de 1600 colonnes de type <code class="type">bigint</code> consommera 12800 octets et
  ne pourra pas tenir dans le bloc.
  Les champs typés <code class="type">text</code>, <code class="type">varchar</code> et <code class="type">char</code> de longueur variable
  peuvent avoir leurs valeurs stockées à l'extérieur dans une table TOAST lorsque cette valeur
  est suffisamment importante pour que cela se produise.
  Un pointeur de 18 octets doit rester à l'intérieur de la ligne dans la table. Pour des longueurs
  moins importantes de champs à longueur variable, un champ entête de 4-octets ou 1-octet est
  utilisé et la valeur est stockée à l'intérieur de la ligne.
 </p><p>
  Les colonnes qui ont été supprimées de la table participent aussi à la limite
  maximum de colonnes. De plus, bien que les valeurs des colonnes supprimées
  pour les nouvelles lignes créées soient marquées en interne comme null, ainsi que
  dans le champ de bits des valeurs null de la ligne, ce champ consomme de l'espace.
 </p><p>
  Chaque table peut enregistrer un maximum théorique de 2^32 valeurs hors
  ligne ;; voir <a class="xref" href="storage-toast.html" title="65.2. TOAST">Section 65.2</a> pour une discussion
  détaillée sur le stockage hors ligne. Cette limite vient de l'utilisation
  d'un OID 32 bits pour identifier chacune de ces valeurs. La limite pratique
  est significativement inférieure à la limite théorique parce que comme
  l'espace d'OID se remplit, trouver un OID toujours libre devient coûteux,
  ce qui ralentit les instructions INSERT/UPDATE. C'est uniquement un
  problème pour les tables contenant plusieurs téra-octets de données ;
  le partitionnement est un contournement possible.
 </p><p>
  Chaque table peut enregistrer un maximum théorique de 2^32 valeurs hors
  ligne ; voir <a class="xref" href="storage-toast.html" title="65.2. TOAST">Section 65.2</a> pour une discussion
  détaillée du stockage hors ligne. Cette limite vient de l'utilisation d'un
  OID sur 32 bits pour identifier chaque valeur. La limite pratique est
  significativement moindre que la limite théorique parce qu'au fur et à mesure
  que l'espace OID se remplit, trouver un OID toujours libre devient coûteux,
  ralentissant de ce fait les instructions INSERT/UPDATE. Typiquement, c'est
  seulement un problème pour les tables contenant plusieurs téraoctets de
  données ; partitionner est un contournement possible.
 </p></div>
