---
title: "53.10. pg_cast"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_cast</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-cast.html">18</a> / <a href="../17/catalog-pg-cast.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-cast.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-auth-members.html" title="53.9. pg_auth_members"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.9. pg_auth_members</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-cast.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-class.html" title="53.11. pg_class">53.11. pg_class <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.10\. <code class="structname">pg\_cast</code> { id="CATALOG-PG-CAST" }

<div class="pgContent"><a id="id-1.10.4.12.2" class="indexterm"></a><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-auth-members.html" title="53.9. pg_auth_members"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.9. pg_auth_members</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-cast.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-class.html" title="53.11. pg_class">53.11. pg_class <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/catalog-pg-cast.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
