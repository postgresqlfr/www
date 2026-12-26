<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>75.1. Règles de déclaration de catalogue système</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial" /><link rel="next" href="system-catalog-initial-data.html" title="75.2. Données initiales du catalogue système" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Règles de déclaration de catalogue système</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="system-catalog-initial-data.html" title="75.2. Données initiales du catalogue système">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 75. Déclaration du catalogue système et contenu initial </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 75.2. Données initiales du catalogue système</td></tr></table></div><div class="sect1" id="SYSTEM-CATALOG-DECLARATIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">75.1. Règles de déclaration de catalogue système <a href="#SYSTEM-CATALOG-DECLARATIONS" class="id_link">#</a></h2></div></div></div><p>
   La partie cruciale d'un fichier d'en-tête de catalogue est une définition de
   structure C décrivant l'agencement de chaque ligne dans le catalogue.  Cela
   commence avec une macro <code class="literal">CATALOG</code>, qui, pour autant que le
   compilateur C est concerné, est juste un raccourci pour <code class="literal">typedef
    struct FormData_<em class="replaceable"><code>catalogname</code></em></code>.
   Chaque champ dans cette structure donne naissance à une colonne de catalogue.
   Les champs peuvent être annotés en utilisant les macros de propriété BKI
   décrites dans <code class="filename">genbki.h</code>, par exemple pour définir une
   valeur par défaut pour un champ pour le marquer comme potentiellement NULL ou
   non. La ligne <code class="literal">CATALOG</code> peut également être annotée,
   avec d'autres macros de propriété décrites dans <code class="filename">genbki.h</code>,
   pour définir d'autres propriétés du catalogue dans son ensemble, par exemple
   s'il s'agit d'une relation partagée.
  </p><p>
   Le code de cache du catalogue système (et la plupart du code concernant le
   catalogue en général) part du principe que la partie de taille fixe de toutes
   les lignes de tous les catalogues système sont vraiment présentes, car il
   associe cette déclaration de structure C sur elles.  Ainsi, tous les champs
   de longueur variable et tous les champs potentiellement NULL doivent être
   placés à la fin, et ils ne peuvent pas être accédés comme des champs de
   structure. Par exemple, si vous essayez de positionner
   <code class="structname">pg_type</code>.<code class="structfield">typrelid</code> à
   NULL, cela échouerait quand certaines parties du code essaient de référencer
   <code class="literal">typetup-&gt;typrelid</code> (ou pire,
   <code class="literal">typetup-&gt;typelem</code>, car cela suit
   <code class="structfield">typrelid</code>).  Cela aurait pour conséquence des
   erreurs aléatoires ou même des erreurs de segmentation.
  </p><p>
   Comme protection contre ce type d'erreurs, les champs de longueur variable
   ou potentiellement NULL ne devraient pas être fait directement visibles
   pour le compilateur C. Cela se fait en les entourant de
   <code class="literal">#ifdef CATALOG_VARLEN</code> ... <code class="literal">#endif</code> (où
   <code class="literal">CATALOG_VARLEN</code> est un symbole qui n'est jamais défini).
   Cela empêche le code C d'imprudemment essayer d'accéder à des champs qui
   pourraient ne pas être là ou pourraient être à des décalage différents.
   Comme protection contre la création de lignes incorrectes, nous exigeons
   que toutes les colonnes qui devraient être non NULL soient marquées comme
   telles dans <code class="structname">pg_attribute</code>.  Le code de <span class="quote">« <span class="quote">bootstrap</span> »</span>
   marquera automatiquement les colonnes comme <code class="literal">NOT NULL</code> si
   elles sont de taille fixe et ne sont précédées d'aucune colonne potentiellement NULL
   ou à taille variable.
   Quand cette règle ne convient pas, vous pouvez forcer un marquage correct en
   utilisant les annotations <code class="literal">BKI_FORCE_NOT_NULL</code> et
   <code class="literal">BKI_FORCE_NULL</code> selon les besoins.
  </p><p>
   Le code client ne devrait pas inclure de fichier d'en-tête de catalogue
   <code class="filename">pg_xxx.h</code>, car ces fichiers peuvent contenir du code C
   qui ne compilerait pas en dehors des processus clients.  (Typiquement, cela
   arrive car ces fichiers contiennent également des déclarations pour des
   fonctions dans des fichiers de <code class="filename">src/backend/catalog/</code>.)
   À la place, le client peut inclure les en-têtes correspondantes
   <code class="filename">pg_xxx_d.h</code> générées, qui contiendront les OID définis
   par des <code class="literal">#define</code> et toute autre donnée qui peut être utile
   pour le code client.  Si vous voulez que des macros ou d'autre code soient
   visibles par le code client, écrivez <code class="literal">#ifdef
    EXPOSE_TO_CLIENT_CODE</code> ... <code class="literal">#endif</code> autour de cette
   section pour demander à <code class="filename">genbki.pl</code> de copier cette
   section dans l'en-tête <code class="filename">pg_xxx_d.h</code>.
  </p><p>
   Une petite partie des catalogues est tellement fondamentale qu'ils ne peuvent
   même pas être créés par la commande <acronym class="acronym">BKI</acronym>
   <code class="literal">create</code> qui est utilisée pour la plupart des catalogues,
   car cette commande a besoin d'écrire des informations dans ces catalogues
   pour décrire les nouveaux catalogues.  Ceux-ci sont appelés les catalogues
   <em class="firstterm">bootstrap</em>, et en définir un nécessite beaucoup de
   travail supplémentaire : vous devez manuellement préparer les entrées
   appropriées pour eux dans le contenu pré-chargé de
   <code class="structname">pg_class</code> et <code class="structname">pg_type</code>, et ces
   entrées auront besoin d'être modifiées pour les futures changements de la
   structure du catalogue.  (Les catalogues <span class="quote">« <span class="quote">bootstrap</span> »</span> nécessitent également des
   entrées pré-chargées dans <code class="structname">pg_attribute</code>, mais
   heureusement, <code class="filename">genbki.pl</code> gère maintenant cette corvée.)
   Évitez de faire des nouveaux catalogues comme catalogue <span class="quote">« <span class="quote">bootstrap</span> »</span> si cela est
   possible.
  </p></div></div></body></html>