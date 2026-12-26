<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.10. pg_cast</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-auth-members.html" title="53.9. pg_auth_members" /><link rel="next" href="catalog-pg-class.html" title="53.11. pg_class" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_cast</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-auth-members.html" title="53.9. pg_auth_members">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-class.html" title="53.11. pg_class">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.9. <code class="structname">pg_auth_members</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.11. <code class="structname">pg_class</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-CAST"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.10. <code class="structname">pg_cast</code> <a href="#CATALOG-PG-CAST" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.12.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_cast</code> stocke les chemins de
   conversion de type de donnée, qu'il s'agisse de ceux par défaut ou ceux
   définis par un utilisateur.
  </p><p>
   <code class="structname">pg_cast</code> ne représente pas toutes les conversions de
   type que le système connaît, seulement celles qui ne peuvent pas se déduire
   à partir de règles génériques. Par exemple, la conversion entre un domaine
   et son type de base n'est pas représentée explicitement dans
   <code class="structname">pg_cast</code>.  Autre exception importante :
   <span class="quote">« <span class="quote">les conversions automatiques d'entrée/sortie</span> »</span>, celles réalisées en
   utilisant les propres fonctions d'entrée/sortie du type de données pour
   convertir vers ou à partir du <code class="type">text</code> ou des autres types de
   chaînes de caractères, ne sont pas représentées explicitement dans
   <code class="structname">pg_cast</code>.
  </p><div class="table" id="id-1.10.4.12.5"><p class="title"><strong>Tableau 53.10. Colonnes de <code class="structname">pg_cast</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_cast" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">castsource</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du type de données source
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">casttarget</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du type de données cible
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">castfunc</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la fonction à utiliser pour réaliser la conversion. 0 si la méthode
        ne requiert pas une fonction.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">castcontext</code> <code class="type">char</code>
       </p>
       <p>
        Indique dans quel contexte la conversion peut être utilisée.
        <code class="literal">e</code> si seules les conversions explicites sont autorisées (avec
        <code class="literal">CAST</code> ou <code class="literal">::</code>).
        <code class="literal">a</code> si les conversions implicites lors de l'affectation à une
        colonne sont autorisées, en plus des conversions explicites.
        <code class="literal">i</code> si les conversions implicites dans les expressions sont
        autorisées en plus des autres cas.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">castmethod</code> <code class="type">char</code>
       </p>
       <p>
        Indique comment la conversion est effectuée.
        <code class="literal">f</code> signifie que la fonction indiquée dans le champ
        <code class="structfield">castfunc</code> est utilisée.
        <code class="literal">i</code> signifie que les fonctions d'entrée/sortie sont utilisées.
        <code class="literal">b</code> signifie que les types sont binairement coercibles, et
        que par conséquent aucune conversion n'est nécessaire.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les fonctions de transtypage listées dans <code class="structname">pg_cast</code>
   doivent toujours prendre le type source de la conversion comme type du
   premier argument et renvoyer le type de destination de la conversion comme
   type de retour. Une fonction de conversion peut avoir jusqu'à trois
   arguments. Le deuxième argument, s'il est présent, doit être de type
   <code class="type">integer</code> ; il reçoit le modificateur de type associé avec le
   type de destination ou 1 s'il n'y en a pas. Le troisième
   argument, s'il est présent, doit être de type <code class="type">boolean</code> ; il
   reçoit <code class="literal">true</code> si la conversion est une conversion explicite,
   <code class="literal">false</code> sinon.
  </p><p>
   Il est possible de créer une entrée <code class="structname">pg_cast</code>
   dans laquelle les types source et cible sont identiques si la fonction associée
   prend plus d'un argument. De telles entrées représentent les
   <span class="quote">« <span class="quote">fonctions de forçage de longueur</span> »</span> qui forcent la validité des valeurs de
   ce type pour une valeur particulière du modificateur de type.
  </p><p>
   Quand une entrée <code class="structname">pg_cast</code> possède des types différents
   pour la source et la cible et une fonction qui prend plus d'un
   argument, le transtypage et le forçage de longueur s'effectuent en une
   seule étape. Lorsqu'une telle entrée n'est pas disponible, le forçage
   vers un type qui utilise un modificateur de type implique deux étapes,
   une de transtypage, l'autre pour appliquer le modificateur.
  </p></div></div></body></html>