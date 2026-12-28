---
title: "8.2. Types monétaires"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types monétaires</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-money.html">18</a> / <a href="../17/datatype-money.html">17</a> / <a href="../16/datatype-money.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="datatype-numeric.html" title="8.1. Types numériques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.1. Types numériques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/datatype-money.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-character.html" title="8.3. Types caractère">8.3. Types caractère <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.2\. Types monétaires { id="DATATYPE-MONEY" }

<div class="pgContent"><p>
    Le type <code class="type">money</code> stocke un montant en devise avec un nombre fixe
    de décimales. Voir le <a class="xref" href="datatype-money.html#DATATYPE-MONEY-TABLE" title="Tableau 8.3. Types monétaires">Tableau 8.3</a>. La précision
    de la partie fractionnée est déterminée par le paramètre <a class="xref" href="runtime-config-client.html#GUC-LC-MONETARY">lc_monetary</a> de la base de données. L'échelle indiquée dans
    la table suppose qu'il y a deux chiffres dans la partie fractionnée. De
    nombreux formats sont acceptés en entrée, dont les entiers et les nombres
    à virgule flottante, ainsi que les formats classiques de devises, comme
    <code class="literal">'$1,000.00'</code>. Le format de sortie est généralement dans
    le dernier format, mais dépend de la locale.
   </p><div class="table" id="DATATYPE-MONEY-TABLE"><p class="title"><strong>Tableau 8.3. Types monétaires</strong></p><div class="table-contents"><table class="table" summary="Types monétaires" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Taille de stockage</th><th>Description</th><th>Étendue</th></tr></thead><tbody><tr><td><code class="type">money</code></td><td>8 octets</td><td>montant monétaire</td><td>-92233720368547758.08 à +92233720368547758.07</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Comme la sortie de type de données est sensible à la locale, la recharge
    de données de type <code class="type">money</code> dans une base de données pourrait ne
    pas fonctionner si la base a une configuration différente pour
    <code class="varname">lc_monetary</code>. Pour éviter les problèmes, avant de
    restaurer une sauvegarde dans une nouvelle base de données, assurez-vous
    que <code class="varname">lc_monetary</code> a la même valeur ou une valeur
    équivalente à celle de la base qui a été sauvegardée.
   </p><p>
    Les valeurs de types <code class="type">numeric</code>, <code class="type">int</code> et
    <code class="type">bigint</code> peuvent être converties en type <code class="type">money</code>. La
    conversion à partir du type <code class="type">real</code> et <code class="type">double
    precision</code> peut être faite en convertissant tout d'abord vers le
    type <code class="type">numeric</code>. Par exemple :
</p></div>

```sql
SELECT '12.34'::float8::numeric::money;
    
```

<div class="pgContent"><p>
    Néanmoins, ce n'est pas recommandé. Les nombres à virgules flottantes ne
    doivent pas être utilisés pour gérer de la monnaie à cause des erreurs
    potentielles d'arrondis.
   </p><p>
    Une valeur <code class="type">money</code> peut être convertie en <code class="type">numeric</code>
    sans perdre de précision. Les conversions vers d'autres types peuvent
    potentiellement perdre en précision et doivent aussi se faire en deux
    étapes :
    </p></div>

```sql
SELECT '52093.89'::money::numeric::float8;
    
```

<div class="pgContent"><p>
   </p><p>
    La division d'une valeur de type <code class="type">money</code> par une valeur de type
    entier est réalisée en tronquant la partie décimale. Pour obtenir un
    résultat arrondi, il faut diviser par une valeur en virgule flottante ou
    convertir la valeur de type <code class="type">money</code> en <code class="type">numeric</code>
    avant de réaliser la division. Il faudra ensuite convertir vers le type
    <code class="type">money</code>. (Cette dernière méthode est préférable pour éviter de
    perdre en précision.) Quand une valeur de type <code class="type">money</code> est
    divisée par une autre valeur de type <code class="type">money</code>, le résultat est
    du type <code class="type">double precision</code> (c'est-à-dire un nombre pur, pas une
    monnaie). Les unités de monnaie s'annulent dans la division.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datatype-numeric.html" title="8.1. Types numériques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.1. Types numériques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/datatype-money.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-character.html" title="8.3. Types caractère">8.3. Types caractère <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/datatype-money.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
