---
title: "9.29. Fonctions trigger"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions trigger</span><div class="supported-versions">Supported Versions: <a href="../18/functions-trigger.html">18</a> / <strong>17</strong> / <a href="../16/functions-trigger.html">16</a> / <a href="../15/functions-trigger.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-admin.html" title="9.28. Fonctions d&#x27;administration système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.28. Fonctions d&#x27;administration système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-trigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d&#x27;événement">9.30. Fonctions de trigger d&#x27;événement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.29\. Fonctions trigger { id="FUNCTIONS-TRIGGER" }

<div class="pgContent"><p>
Bien que la très grande majorité des triggers implique des fonctions
triggers écrites par les utilisateurs,
<span class="productname">PostgreSQL</span> fournit quelques fonctions triggers
natives, pouvant être utilisées directement dans des triggers définis par
un utilisateur. Elles sont résumées dans <a class="xref" href="functions-trigger.html#BUILTIN-TRIGGERS-TABLE" title="Tableau 9.107. Fonctions triggers natives">Tableau 9.107</a>. (Des fonctions triggers natives
supplémentaires existent pour implémenter des contraintes de clés
étrangères et des contraintes d'index différés. Ce ne sont pas celles
documentées ici car les utilisateurs ne les utilisent pas directement.)
</p><p>
Pour plus d'informations sur la création de triggers, voir <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>.
</p><div class="table" id="BUILTIN-TRIGGERS-TABLE"><p class="title"><strong>Tableau 9.107. Fonctions triggers natives</strong></p><div class="table-contents"><table class="table" summary="Fonctions triggers natives" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
     Fonction
    </p>
    <p>
     Description
    </p>
    <p>
     Exemple d'utilisation
    </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.35.4.2.2.1.1.1.1" class="indexterm"></a>
     <code class="function">suppress_redundant_updates_trigger</code> ( )
     → <code class="returnvalue">trigger</code>
    </p>
    <p>
     Supprime les opérations de mise à jour à vide. Voir ci-dessous pour
     les détails.
    </p>
    <p>
     <code class="literal">CREATE TRIGGER ... suppress_redundant_updates_trigger()</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.35.4.2.2.2.1.1.1" class="indexterm"></a>
     <code class="function">tsvector_update_trigger</code> ( )
     → <code class="returnvalue">trigger</code>
    </p>
    <p>
     Met à jour automatiquement une colonne <code class="type">tsvector</code> à partir
     de la ou les colonnes documents associées. La configuration de
     recherche plein texte à utiliser est indiquée par son nom comme
     argument du trigger. Voir <a class="xref" href="textsearch-features.html#TEXTSEARCH-UPDATE-TRIGGERS" title="12.4.3. Triggers pour les mises à jour automatiques">Section 12.4.3</a>
     pour les détails.
    </p>
    <p>
     <code class="literal">CREATE TRIGGER ... tsvector_update_trigger(tsvcol, 'pg_catalog.swedish', title, body)</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.35.4.2.2.3.1.1.1" class="indexterm"></a>
     <code class="function">tsvector_update_trigger_column</code> ( )
     → <code class="returnvalue">trigger</code>
    </p>
    <p>
     Met à jour automatiquement une colonne <code class="type">tsvector</code> à partir
     d'une ou plusieurs colonnes textes associées. La configuration de
     recherche plein texte à utiliser est prise à partir d'une colonne de
     type <code class="type">regconfig</code> dans la table. Voir <a class="xref" href="textsearch-features.html#TEXTSEARCH-UPDATE-TRIGGERS" title="12.4.3. Triggers pour les mises à jour automatiques">Section 12.4.3</a> pour les détails.
    </p>
    <p>
     <code class="literal">CREATE TRIGGER ... tsvector_update_trigger_column(tsvcol, tsconfigcol, title, body)</code>
    </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
La fonction <code class="function">suppress_redundant_updates_trigger</code>, quand
appliqué sur un trigger <code class="literal">BEFORE UPDATE</code> niveau ligne,
empêchera toute mise à jour qui ne change pas réellement les données dans
la ligne. Ceci surcharge le comportement habituel qui est de toujours
réaliser une mise à jour physique de la ligne, que les données changent ou
pas. (Ce comportement habituel rend les mises à jour plus rapides vu qu'il
n'est pas besoin de vérifier, et est aussi plus utile dans certains cas.)
</p><p>
Idéalement, vous devriez éviter d'exécuter des mises à jour qui ne
changent pas vraiment les données de l'enregistrement. Des mises à jour
redondantes peuvent prendre un temps considérable, tout spécialement si
beaucoup d'index sont à mettre à jour, et l'espace des lignes mortes sera
à nettoyer plus tard. Cependant, détecter ce genre de cas dans le code
client n'est pas toujours simple, voire possible, et écrire des
expressions pour les détecter peut être source d'erreurs. Une alternative
revient à utiliser
<code class="function">suppress_redundant_updates_trigger</code>, qui ignorera les
mises à jour qui ne modifient pas les données. Vous devez faire attention
en l'utilisant. Le trigger prend un peu de temps pour chaque
enregistrement, donc si la majorité des enregistrements affectés par les
mises à jour fait un changement, l'utilisation de ce trigger rendra les
mises à jour plus lentes en moyenne.
</p><p>
La fonction <code class="function">suppress_redundant_updates_trigger</code> peut
être ajoutée ainsi à une table :
</p></div>

```sql
CREATE TRIGGER z_min_update
BEFORE UPDATE ON tablename
FOR EACH ROW EXECUTE FUNCTION suppress_redundant_updates_trigger();
```

<div class="pgContent"><p>
Dans la plupart des cas, vous avez besoin d'exécuter ce trigger à la fin
pour chaque ligne, pour qu'il n'écrase pas l'exécution d'autres triggers
qui voudraient modifier la ligne. Gardez en tête que les triggers sont
exécutés dans l'ordre alphabétique de leur nom, vous devez de ce fait
choisir un nom de trigger qui le fait arriver en dernier parmi les
triggers de cette table. (D'où le préfixe <span class="quote">« <span class="quote">z</span> »</span> dans
l'exemple.)
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-admin.html" title="9.28. Fonctions d&#x27;administration système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.28. Fonctions d&#x27;administration système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-trigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d&#x27;événement">9.30. Fonctions de trigger d&#x27;événement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/functions-trigger.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-trigger.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
