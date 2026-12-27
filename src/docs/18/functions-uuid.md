---
title: "9.14. Fonctions UUID"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions UUID</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/functions-uuid.html">17</a> / <a href="../16/functions-uuid.html">16</a> / <a href="../15/functions-uuid.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-xml.html" title="9.15. Fonctions XML">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.13. Fonctions et opérateurs de recherche plein texte </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.15. Fonctions XML</td></tr></table></div></div>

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
 </p></div>
