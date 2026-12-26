<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>12.9. Types d'index préférés pour la recherche plein texte</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="textsearch-debugging.html" title="12.8. Tester et déboguer la recherche plein texte" /><link rel="next" href="textsearch-psql.html" title="12.10. Support de psql" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Types d'index préférés pour la recherche plein texte</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="textsearch-debugging.html" title="12.8. Tester et déboguer la recherche plein texte">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="textsearch-psql.html" title="12.10. Support de psql">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">12.8. Tester et déboguer la recherche plein texte </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 12.10. Support de <span class="application">psql</span></td></tr></table></div><div class="sect1" id="TEXTSEARCH-INDEXES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">12.9. Types d'index préférés pour la recherche plein texte <a href="#TEXTSEARCH-INDEXES" class="id_link">#</a></h2></div></div></div><a id="id-1.5.11.12.2" class="indexterm"></a><p>
   Il existe deux types d'index qui peuvent être utilisés pour accélérer les
   recherches plein texte :
   <a class="link" href="gin.html" title="Chapitre 70. Index GIN"><acronym class="acronym">GIN</acronym></a> et
   <a class="link" href="gist.html" title="Chapitre 68. Index GiST"><acronym class="acronym">GiST</acronym></a>.
   Notez que les index ne sont pas obligatoires pour
   la recherche plein texte, mais, dans les cas où une colonne est utilisée
   fréquemment dans une recherche, un index sera suffisamment intéressant.
  </p><p>
   Pour créer un tel index, faites l'un des deux :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      <a id="id-1.5.11.12.4.1.1.1.1" class="indexterm"></a>

      <code class="literal">CREATE INDEX <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>table</code></em> USING GIN(<em class="replaceable"><code>colonne</code></em>);</code>
     </span></dt><dd><p>
       Crée un index GIN (Generalized Inverted Index).
       La <em class="replaceable"><code>colonne</code></em> doit être de type
       <code class="type">tsvector</code>.
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.12.4.1.2.1.1" class="indexterm"></a>

      <code class="literal">CREATE INDEX <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>table</code></em> USING GIST (<em class="replaceable"><code>colonne</code></em> [ { DEFAULT | tsvector_ops } (siglen = <em class="replaceable"><code>nombre</code></em>) ] );</code>
     </span></dt><dd><p>
       Crée un index GiST (Generalized Search Tree).
       La <em class="replaceable"><code>colonne</code></em> peut être de type
       <code class="type">tsvector</code> ou <code class="type">tsquery</code>. Le paramètre entier
       optionnel <code class="literal">siglen</code> détermine la longueur de la
       signature en octets (voir ci-dessous pour les détails).
      </p></dd></dl></div><p>
  </p><p>
   Les index GIN sont le type d'index préféré pour la recherche plein texte.
   En tant qu'index inversés, ils contiennent une entrée d'index pour chaque
   mot (lexème), avec une liste compressée des emplacements correspondants.
   Les recherches multimots peuvent trouver la première correspondance, puis
   utiliser l'index pour supprimer les lignes qui ne disposent pas des autres
   mots recherchés. Les index GIN stockent uniquement les mots (lexèmes) des
   valeurs de type <code class="type">tsvector</code>, et non pas les labels de poids. De
   ce fait, une vérification de la ligne de table est nécessaire quand une
   recherche implique les poids.
  </p><p>
   Un index GiST est <em class="firstterm">à perte</em>, signifiant que l'index
   peut produire des faux positifs, et il est nécessaire de vérifier la ligne
   de la table pour les éliminer. <span class="productname">PostgreSQL</span> le
   fait automatiquement si nécessaire. Les index GiST sont à perte, car chaque
   document est représenté dans l'index par une signature à longueur fixe. La
   longueur de la signature en octets est déterminée par la valeur du
   paramètre optionnel de type entier nommé <code class="literal">siglen</code>. La
   longueur par défaut de la signature (quand <code class="literal">siglen</code> n'est
   pas indiqué) est 124 octets, la longueur maximale est de 2024 octets. La
   signature est générée par le hachage de chaque mot en un bit aléatoire dans
   une chaîne à n bits, tous ces bits étant assemblés dans une opération OR
   qui produit une signature du document sur n bits. Quand deux hachages de
   mots sont identiques, nous avons un faux positif. Si tous les mots de la
   requête ont une correspondance (vraie ou fausse), alors la ligne de la
   table doit être récupérée pour voir si la correspondance est correcte. Des
   signatures plus longues amènent à une recherche plus précise (en parcourant
   une fraction plus réduite de l'index et un plus petit nombre de blocs dans
   la table), au prix d'un index plus gros.
  </p><p>
   Un index GiST peut être couvrant, c'est-à-dire utiliser la clause
   <code class="literal">INCLUDE</code>. Les colonnes incluses peuvent avoir des
   types de données sans aucune classe d'opérateurs GiST.
   Les attributs inclus seront stockés sans compression.
  </p><p>
   La perte implique une dégradation des performances à cause de
   récupérations inutiles d'enregistrements de la table qui s'avèrent être de
   fausses correspondances. Comme les accès aléatoires aux enregistrements de
   la table sont lents, ceci limite l'utilité des index GiST. La probabilité de
   faux positifs dépend de plusieurs facteurs, en particulier le nombre de
   mots uniques, donc l'utilisation de dictionnaires qui réduisent ce nombre
   est recommandée.
  </p><p>
   Notez que le temps de construction de l'index <acronym class="acronym">GIN</acronym> peut
   souvent être amélioré en augmentant <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a> alors qu'un index
   <acronym class="acronym">GiST</acronym> n'est pas sensible à ce paramètre.
  </p><p>
   Le partitionnement de gros ensembles et l'utilisation intelligente des index
   GIN et GiST autorise l'implémentation de recherches très rapides avec une
   mise à jour en ligne. Le partitionnement peut se faire au niveau de la base
   en utilisant l'héritage, ou en distribuant les documents sur des serveurs
   et en récupérant les résultats de la recherche, par exemple via un accès
   <a class="link" href="ddl-foreign-data.html" title="5.12. Données distantes">Foreign Data</a>. Ce dernier est
   possible, car les fonctions de score utilisent les informations
   locales.</p></div></div></body></html>