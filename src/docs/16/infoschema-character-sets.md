---
title: "37.7. character_sets"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">character_sets</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-character-sets.html">18</a> / <a href="../17/infoschema-character-sets.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-character-sets.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="infoschema-attributes.html" title="37.6. attributes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 37.6. attributes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="information-schema.html" title="Chapitre 37. Schéma d&#x27;information"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/infoschema-character-sets.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="infoschema-check-constraint-routine-usage.html" title="37.8. check_constraint_routine_usage">37.8. check_constraint_routine_usage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 37\.7\. <code class="literal">character\_sets</code> { id="INFOSCHEMA-CHARACTER-SETS" }

<div class="pgContent"><p>
   La vue <code class="literal">character_sets</code> identifie les jeux de
   caractères disponibles pour la base de données courante. Comme
   PostgreSQL ne supporte pas plusieurs jeux de caractères dans une
   base de données, cette vue n'en affiche qu'une, celle qui correspond
   à l'encodage de la base de données.
  </p><p>
   Les termes suivants sont utilisés dans le standard SQL :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">répertoire de caractères (<span class="foreignphrase"><em class="foreignphrase">character repertoire</em></span></span></dt><dd><p>
       Un ensemble abstrait de caractères, par exemple
       <code class="literal">UNICODE</code>, <code class="literal">UCS</code> ou
       <code class="literal">LATIN1</code>. Non exposé en tant qu'objet SQL mais
       visible dans cette vue.
      </p></dd><dt><span class="term">forme d'encodage de caractères (<span class="foreignphrase"><em class="foreignphrase">character encoding form</em></span>)</span></dt><dd><p>
       Un encodage d'un certain répertoire de caractères. La plupart
       des anciens répertoires de caractères utilisent seulement un
       encodage. Du coup, il n'y a pas de noms séparés pour eux (par
       exemple <code class="literal">LATIN2</code> est une forme d'encodage
       applicable au répertoire <code class="literal">LATIN2</code>). Par contre,
       Unicode dispose des formats d'encodage <code class="literal">UTF8</code>,
       <code class="literal">UTF16</code>, etc. (ils ne sont pas tous supportés
       par PostgreSQL). Les formes d'encodage ne sont pas exposés comme
       un objet SQL mais ils sont visibles dans cette vue.
      </p></dd><dt><span class="term">jeu de caractères (<span class="foreignphrase"><em class="foreignphrase">character set</em></span>)</span></dt><dd><p>
       Un objet SQL nommé qui identifie un répertoire de caractères, un
       encodage de caractères et un collationnement par défaut. Un jeu
       de caractères prédéfini aura généralement le même nom qu'une
       forme d'encodage mais les utilisateurs peuvent définir d'autres
       noms. Par exemple, le jeu de caractères <code class="literal">UTF8</code>
       identifiera typiquement le répertoire des caractères
       <code class="literal">UCS</code>, la forme d'encodage <code class="literal">UTF8</code>
       et un collationnement par défaut.
      </p></dd></dl></div><p>

   Dans PostgreSQL, un <span class="quote">« <span class="quote">encodage</span> »</span> peut être vu comme un
   jeu de caractères ou une forme d'encodage des caractères. Ils auront
   le même nom et il n'y en a qu'un dans une base de données.
  </p><div class="table" id="id-1.7.6.11.4"><p class="title"><strong>Tableau 37.5. Colonnes de <code class="structname">character_sets</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de character_sets" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Les jeux de caractères ne sont pas actuellement implémentés
        comme des objets du schéma, donc cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Les jeux de caractères ne sont pas actuellement implémentés
        comme des objets du schéma, donc cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du jeu de caractères, mais affiche actuellement le nom
        de l'encodage de la base de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_repertoire</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Répertoire des caractères, affichant <code class="literal">UCS</code>
        si l'encodage est <code class="literal">UTF8</code>, et le nom de
        l'encodage sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">form_of_use</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Forme d'encodage des caractères, identique à l'encodage de
        la base de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_collate_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le collationnement par
        défaut (toujours la base de données courante si un collationnement
        est identifié)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_collate_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le collationnement par défaut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_collate_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du collationnement par défaut. Il est identifié comme le
        collationnement qui correspond aux paramètres
        <code class="literal">COLLATE</code> et <code class="literal">CTYPE</code> pour la
        base de données courante. S'il n'y a pas de collationnement, cette
        colonne, le schéma associé et les colonnes du catalogue sont NULL.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="infoschema-attributes.html" title="37.6. attributes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 37.6. attributes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="information-schema.html" title="Chapitre 37. Schéma d&#x27;information"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/infoschema-character-sets.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="infoschema-check-constraint-routine-usage.html" title="37.8. check_constraint_routine_usage">37.8. check_constraint_routine_usage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/infoschema-character-sets.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/information_schema.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
