---
title: "9.14. Fonctions UUID"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions UUID</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/functions-uuid.html">17</a> / <a href="../16/functions-uuid.html">16</a> / <a href="../15/functions-uuid.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.13. Fonctions et opérateurs de recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-uuid.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-xml.html" title="9.15. Fonctions XML">9.15. Fonctions XML <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.14\. Fonctions UUID { id="FUNCTIONS-UUID" }

<div class="pgContent"><a id="id-1.5.8.20.2" class="indexterm"></a><a id="id-1.5.8.20.3" class="indexterm"></a><a id="id-1.5.8.20.4" class="indexterm"></a><a id="id-1.5.8.20.5" class="indexterm"></a><a id="id-1.5.8.20.6" class="indexterm"></a><a id="id-1.5.8.20.7" class="indexterm"></a><p>
  <a class="xref" href="functions-uuid.html#FUNC_UUID_GEN_TABLE" title="Tableau 9.45. UUID Generation Functions">Tableau 9.45</a> montre les fonctions
  <span class="productname">PostgreSQL</span> qui peuvent être utilisées pour générer
  des UUID.
 </p><div class="table" id="FUNC_UUID_GEN_TABLE"><p class="title"><strong>Tableau 9.45. <acronym class="acronym">UUID</acronym> Generation Functions</strong></p><div class="table-contents"><table class="table" summary="UUID Generation Functions" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
       </p>
      <p>
       Exemple
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">gen_random_uuid</code>
       → <code class="returnvalue">uuid</code>
      </p>
      <p class="func_signature">
       <code class="function">uuidv4</code> ()
       → <code class="returnvalue">uuid</code>
      </p>
      <p>
        Génère un UUID version 4 (aléatoire).
      </p>
      <p>
       <code class="literal">gen_random_uuid()</code>
       → <code class="returnvalue">5b30857f-0bfa-48b5-ac0b-5c64e28078d1</code>
      </p>
      <p>
       <code class="literal">uuidv4()</code>
       → <code class="returnvalue">b42410ee-132f-42ee-9e4f-09a6485c95b8</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">uuidv7</code>
       ( [<span class="optional"> <em class="parameter"><code>shift</code></em> <code class="type">interval</code> </span>] )
       → <code class="returnvalue">uuid</code>
      </p>
      <p>
       Génère un UUID version 7 (trié par date). L'horodatage est calculé en
       utilisant l'horodatage UNIX avec une précision à la milliseconde +
       horodatage inférieur à la milliseconde + aléatoire. Le paramètre
       optionnel <em class="parameter"><code>shift</code></em> décalera l'horloge calculée en
       utilisant l'<code class="type">interval</code>. Les valeurs infinies d'intervalle
       ne sont pas acceptées. L'horodatage décalé doit tomber dans
       l'intervalle supporté par le champ d'horodatage à la miliseconde de
       l'UUID version 7 : de 1970-01-01 00:00:00 UTC à approximativement
       l'année 10889. Une erreur est levée si l'horodatage résultant est en
       dehors de cet intervalle.
       range.
      </p>
      <p>
       <code class="literal">uuidv7()</code>
       → <code class="returnvalue">019535d9-3df7-79fb-b466-fa907fa17f9e</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
   Le module <a class="xref" href="uuid-ossp.html" title="F.49. uuid-ossp -- un générateur d'UUID">uuid-ossp</a> fournit des fonctions supplémentaires qui
   implémentent d'autres algorithmes standards pour générer les UUID.
  </p></div><p>
  <a class="xref" href="functions-uuid.html#FUNC_UUID_EXTRACT_TABLE" title="Tableau 9.46. Fonctions d'extraction des UUID">Tableau 9.46</a> montre les fonctions
  <span class="productname">PostgreSQL</span> qui peuvent être utilisées pour extraire des
  informations des UUID.
 </p><div class="table" id="FUNC_UUID_EXTRACT_TABLE"><p class="title"><strong>Tableau 9.46. Fonctions d'extraction des <acronym class="acronym">UUID</acronym></strong></p><div class="table-contents"><table class="table" summary="Fonctions d'extraction des UUID" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">uuid_extract_timestamp</code>
       ( <code class="type">uuid</code> )
       → <code class="returnvalue">timestamp with time zone</code>
      </p>
      <p>
       Extrait un <code class="type">timestamp with time zone</code> à partir des versions 1 et
       7 d'UUID. Pour les autres versions, cette fonction renvoit NULL. Notez que
       l'horodatage extrait n'est pas nécessairement identique à l'heure où
       l'UUID a été généré ; ceci dépend de l'implémentation qui a généré
       l'UUID.
      </p>
      <p>
       <code class="literal">uuid_extract_timestamp('019535d9-3df7-79fb-b466-​fa907fa17f9e'::uuid)</code>
        → <code class="returnvalue">2025-02-23 21:46:24.503-05</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">uuid_extract_version</code>
       ( <code class="type">uuid</code> )
       → <code class="returnvalue">smallint</code>
      </p>
      <p>
       Extrait la version d'un UUID d'une des variantes décrites dans
       <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc9562" target="_top">RFC 9562</a>.
       Pour les autres variantes, cette fonction renvoie NULL. Par exemple, pour un
       UUID généré par <code class="function">gen_random_uuid</code>, cette fonction renverra
       4.
      </p>
      <p>
       <code class="literal">uuid_extract_version('41db1265-8bc1-4ab3-992f-​885799a4af1d'::uuid)</code>
       → <code class="returnvalue">4</code>
      </p>
      <p>
       <code class="literal">uuid_extract_version('019535d9-3df7-79fb-b466-​fa907fa17f9e'::uuid)</code>
       → <code class="returnvalue">7</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  <span class="productname">PostgreSQL</span> fournit aussi les opérateurs de
  comparaison habituels affichés dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> pour les UUID.
 </p><p>
  Voir <a class="xref" href="datatype-uuid.html" title="8.12. Type UUID">Section 8.12</a> pour les détails sur les types de données
  <code class="type">uuid</code> dans <span class="productname">PostgreSQL</span>.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.13. Fonctions et opérateurs de recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-uuid.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-xml.html" title="9.15. Fonctions XML">9.15. Fonctions XML <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/functions-uuid.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-uuid.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
