---
title: "7.6. LIMIT et OFFSET"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node"><code class="literal">LIMIT</code> et <code class="literal">OFFSET</code></span><div class="supported-versions">Supported Versions: <a href="../18/queries-limit.html">18</a> / <strong>17</strong> / <a href="../16/queries-limit.html">16</a> / <a href="../15/queries-limit.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.5. Tri des lignes (ORDER BY)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/queries-limit.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-values.html" title="7.7. Listes VALUES">7.7. Listes VALUES <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 7\.6\. <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code> { id="QUERIES-LIMIT" }

<div class="pgContent"><a id="id-1.5.6.10.2" class="indexterm"></a><a id="id-1.5.6.10.3" class="indexterm"></a><p>
     <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code> vous permettent de retrouver seulement
     une portion des lignes générées par le reste de la requête :
     </p><pre class="synopsis">SELECT <em class="replaceable"><code>liste_selection</code></em>
    FROM <em class="replaceable"><code>expression_table</code></em>
    [<span class="optional"> ORDER BY ...</span>]
    [<span class="optional"> LIMIT { <em class="replaceable"><code>count</code></em> | ALL } </span>]
    [<span class="optional"> OFFSET <em class="replaceable"><code>start</code></em> </span>]</pre><p>
  </p><p>
   Si un nombre limite est donné, pas plus que ce nombre de lignes ne sera renvoyé
   (mais peut-être moins si la requête récupère moins de lignes). <code class="literal">LIMIT
   ALL</code> revient à ne pas spécifier la clause <code class="literal">LIMIT</code>.
  </p><p>
   <code class="literal">OFFSET</code> indique de passer ce nombre de lignes avant de renvoyer
   les lignes restantes. <code class="literal">OFFSET 0</code> revient à oublier la clause
   <code class="literal">OFFSET</code>, tout comme <code class="literal">OFFSET</code> avec un argument
   NULL.
  </p><p>
   Si à la fois <code class="literal">OFFSET</code> et <code class="literal">LIMIT</code>
   apparaissent, alors les <code class="literal">OFFSET</code> lignes sont laissées avant de
   commencer le renvoi des <code class="literal">LIMIT</code> lignes.
  </p><p>
   Lors de l'utilisation de <code class="literal">LIMIT</code>, il est important d'utiliser une
   clause <code class="literal">ORDER BY</code> contraignant les lignes résultantes dans un ordre
   unique. Sinon, vous obtiendrez un sous-ensemble non prévisible de lignes de
   la requête. Vous pourriez demander les lignes de 10 à 20, mais dans quel
   ordre ? L'ordre est inconnu si vous ne spécifiez pas <code class="literal">ORDER
   BY</code>.
  </p><p>
   L'optimiseur de requêtes prend <code class="literal">LIMIT</code> en compte lors de la
   génération des plans de requêtes, de façon à ce que vous obteniez
   différents plans (avec différents ordres de lignes) suivant ce que vous
   donnez à <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code>. Du coup, utiliser des
   valeurs <code class="literal">LIMIT</code>/<code class="literal">OFFSET</code> différentes pour sélectionner
   des sous-ensembles différents d'un résultat de requête <span class="emphasis"><em>donnera des
   résultats inconsistants</em></span> sauf si vous forcez un ordre de
   résultat prévisible avec <code class="literal">ORDER BY</code>. Ceci n'est pas un bogue ;
   c'est une conséquence inhérente au fait que le SQL ne promette pas de
   délivrer les résultats d'une requête dans un ordre particulier sauf si
   <code class="literal">ORDER BY</code> est utilisé pour contraindre l'ordre.
  </p><p>
   Les lignes passées par une clause <code class="literal">OFFSET</code> devront toujours être
   traitées à l'intérieur du serveur ; du coup, un <code class="literal">OFFSET</code>
   important peut être inefficace.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.5. Tri des lignes (ORDER BY)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/queries-limit.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-values.html" title="7.7. Listes VALUES">7.7. Listes VALUES <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/queries-limit.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/queries.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
