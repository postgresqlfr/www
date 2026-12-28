---
title: "PREPARE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">PREPARE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-prepare.html">18</a> / <a href="../17/sql-prepare.html">17</a> / <a href="../16/sql-prepare.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-notify.html" title="NOTIFY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> NOTIFY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-prepare.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION">PREPARE TRANSACTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-PREPARE"></a><div class="titlepage"></div><a id="id-1.9.3.159.1" class="indexterm"></a><a id="id-1.9.3.159.2" class="indexterm"></a></div>

## <span class="refentrytitle">PREPARE</span>

<div class="pgContent"><p>PREPARE — prépare une instruction pour exécution</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">PREPARE <em class="replaceable"><code>nom</code></em> [ (<em class="replaceable"><code>type_données</code></em> [, ...] ) ] AS <em class="replaceable"><code>instruction</code></em>
  </pre></div>

## Description { id="id-1.9.3.159.6" }

<div class="pgContent"><p>
   <code class="command">PREPARE</code> crée une instruction préparée. Une instruction
   préparée est un objet côté serveur qui peut être utilisé pour optimiser les
   performances. Quand l'instruction <code class="command">PREPARE</code> est exécutée,
   l'instruction spécifiée est lue, analysée et réécrite. Quand une
   commande <code class="command">EXECUTE</code> est lancée par la suite, l'instruction
   préparée est planifiée et exécutée. Cette division du travail évite une analyse
   répétitive tout en permettant au plan d'exécution de dépendre des valeurs
   spécifiques du paramètre.
  </p><p>
   Les instructions préparées peuvent prendre des paramètres : les valeurs
   sont substituées dans l'instruction lorsqu'elle est exécutée. Lors de la
   création de l'instruction préparée, faites référence aux paramètres suivant
   leur position, <code class="literal">$1</code>, <code class="literal">$2</code>, etc. Une liste
   correspondante des types de données des paramètres peut être spécifiée si
   vous le souhaitez. Quand le type de donnée d'un paramètre n'est pas indiqué
   ou est déclaré comme inconnu (<code class="literal">unknown</code>), le type est
   inféré à partir du contexte dans lequel le paramètre est référencé en premier
   (si possible). Lors de l'exécution de l'instruction, indiquez les valeurs
   réelles de ces paramètres dans l'instruction <code class="command">EXECUTE</code>.
   Référez-vous à <a class="xref" href="sql-execute.html" title="EXECUTE"><span class="refentrytitle">EXECUTE</span></a>
   pour plus d'informations à ce sujet.
  </p><p>
   Les instructions préparées sont seulement stockées pour la durée
   de la session en cours. Lorsque la session se termine, l'instruction préparée
   est oubliée et, du coup, elle doit être recréée avant d'être utilisée de
   nouveau. Ceci signifie aussi qu'une seule instruction préparée ne peut pas
   être utilisée par plusieurs clients de bases de données simultanément ;
   néanmoins, chaque client peut créer sa propre instruction préparée à
   utiliser. Les instructions préparées peuvent être supprimées manuellement
   en utilisant la commande <a class="link" href="sql-deallocate.html" title="DEALLOCATE"><code class="command">DEALLOCATE</code></a>.
  </p><p>
   Les instructions préparées sont principalement intéressantes quand une seule
   session est utilisée pour exécuter un grand nombre
   d'instructions similaires. La différence de performances est
   potentiellement significative si les instructions sont complexes à
   planifier ou à réécrire, par exemple, si la requête implique une jointure de
   plusieurs tables ou requiert l'application de différentes règles. Si
   l'instruction est relativement simple à planifier ou à réécrire mais
   assez coûteuse à exécuter, l'avantage de performance des instructions
   préparées est moins net.
  </p></div>

## Paramètres { id="id-1.9.3.159.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Un nom quelconque donné à cette instruction préparée particulière. Il
      doit être unique dans une session et est utilisé par la suite pour
      exécuter ou désallouer cette instruction préparée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_données</code></em></span></dt><dd><p>
      Le type de données d'un paramètre de l'instruction préparée. Si le type
      de données d'un paramètre particulier n'est pas spécifié ou est spécifié
      comme étant inconnu (<code class="literal">unknown</code>), il sera inferré à
      partir du contexte dans lequel le paramètre est référencé en premier.
      Pour référencer les paramètres de l'instruction préparée, utilisez
      <code class="literal">$1</code>, <code class="literal">$2</code>, etc.
     </p></dd><dt><span class="term"><em class="replaceable"><code>instruction</code></em></span></dt><dd><p>
      Toute instruction <code class="command">SELECT</code>, <code class="command">INSERT</code>,
      <code class="command">UPDATE</code>, <code class="command">DELETE</code>, <code class="command">MERGE</code>
      ou <code class="command">VALUES</code>.
     </p></dd></dl></div></div>

## Notes { id="SQL-PREPARE-NOTES" }

<div class="pgContent"><p>
   Une requête préparée peut être exécutée soit avec un <em class="firstterm">plan
    générique</em> soit avec un <em class="firstterm">plan
    personnalisé</em>. Un plan générique est le même pour toutes les
   exécutions alors qu'un plan personnalisé est généré pour une exécution
   spécifique en utilisant les valeurs des paramètres données lors de son
   appel. L'utilisation d'un plan générique évite une charge supplémentaire
   pour la planification mais, dans certaines situations, un plan personnalisé
   sera bien plus efficace à exécuter parce que le planificateur pourra
   utiliser sa connaissance des valeurs des paramètres. (Bien sûr, si la
   requête préparée n'a pas de paramètres, ceci n'a pas d'intérêt et un plan
   générique sera toujours utilisé.)
  </p><p>
   Par défaut (autrement dit, quand <a class="xref" href="runtime-config-query.html#GUC-PLAN-CACHE_MODE">plan_cache_mode</a> est
   configuré à <code class="literal">auto</code>), le serveur choisira automatiquement
   l'utilisation d'un plan générique ou personnalisé pour une requête préparée
   utilisant des paramètres. La règle actuelle pour ceci est que les cinq
   premières exécutions sont réalisées avec des plans personnalisés et le coût
   moyen estimé pour ces plans est calculé. Un plan générique est créé et son
   estimation de coût est comparé au coût moyens des cinq plans personnalisés.
   Les exécutions suivantes utilisent le plan générique si son coût n'est pas
   tellement plus élevé que le coût moyen des plans personnalisés pour éviter
   de perdre du temps sur la planification.
  </p><p>
   Cette heuristique peut être surchargée, en forçant le serveur à utiliser
   soit des plans génériques soit des plans personnalisés, en configurant
   <code class="varname">plan_cache_mode</code> à, respectivement,
   <code class="literal">force_generic_plan</code> ou
   <code class="literal">force_custom_plan</code>. Ce paramètre est principalement utile
   si l'estimation de coût du plan générique est très mauvais, autorisant son
   choix même si le coût réel est bien plus important que celui d'un plan
   personnalisé.
  </p><p>
   Pour examiner le plan de requête que <span class="productname">PostgreSQL</span>
   utilise pour une instruction préparée, utilisez <a class="link" href="sql-explain.html" title="EXPLAIN"><code class="command">EXPLAIN</code></a>,
   par exemple :
   </p></div>

```sql
EXPLAIN EXECUTE nom(valeurs_parametres);
   
```

<div class="pgContent"><p>
   Si un plan générique est utilisé, il contiendra des symboles
   <code class="literal">$<em class="replaceable"><code>n</code></em></code>, alors qu'un plan
   personnalisé contiendra les valeurs fournies pour les paramètres.
  </p><p>
   Pour plus d'informations sur la planification de la requête et les
   statistiques récupérées par <span class="productname">PostgreSQL</span> dans ce
   but, voir la documentation de <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle" id="SQL-ANALYZE-TITLE">ANALYZE</span></a>.
  </p><p>
   Bien que le but principal d'une requête préparée est déviter une analyse et
   une planification répétée, <span class="productname">PostgreSQL</span> forcera une
   nouvelle analyse et une nouvelle planification de la requête à chaque fois
   que les objets de la base utilisés dans la requête auront vus leur
   définition modifiée (requête DDL) or their planner statistics have
   been updated depuis la dernière utilisation de la
   requête préparée. De plus, si la valeur de <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a>
   change d'une exécution à l'autre, la requête sera de nouveau analysée d'après
   la nouvelle valeur du paramètre <code class="varname">search_path</code>. (Ce dernier
   comportement est nouveau depuis <span class="productname">PostgreSQL</span> 9.3.) Ces
   règles font d'une requête préparée l'équivalent sémantique de la soumission
   sans fin de la même requête, avec de meilleures performances si aucun objet
   n'est modifié, tout spécialement si le meilleur plan reste le même au travers
   des utilisations. Un exemple d'un cas où l'équivalence sémantique n'est pas
   parfaite est que, si la requête fait référence à une table dont le nom n'est pas
   qualifié du nom du schéma et qu'une nouvelle table de même nom est créée dans
   un schéma apparaissant avant dans le paramètre <code class="varname">search_path</code>,
   aucune nouvelle analyse n'intervient vu qu'aucun objet de la requête n'a été
   modifié. Néanmoins, si une autre modification force une nouvelle analyse, la
   nouvelle table sera référencée dans les utilisations suivantes.
  </p><p>
   Vous pouvez voir toutes les instructions préparées disponibles dans la session
   en exécutant une requête sur la vue système <a class="link" href="view-pg-prepared-statements.html" title="54.15. pg_prepared_statements"><code class="structname">pg_prepared_statements</code></a>.
  </p></div>

## Exemples { id="SQL-PREPARE-EXAMPLES" }

<div class="pgContent"><p>
   Crée une instruction préparée pour une instruction <code class="command">INSERT</code>,
   puis l'exécute :
   </p></div>

```sql
PREPARE fooplan (int, text, bool, numeric) AS
    INSERT INTO foo VALUES($1, $2, $3, $4);
EXECUTE fooplan(1, 'Hunter Valley', 't', 200.00);
   
```

<div class="pgContent"><p>
  </p><p>
   Crée une instruction préparée pour une instruction <code class="command">SELECT</code>,
   puis l'exécute :
   </p></div>

```sql
PREPARE usrrptplan (int) AS
    SELECT * FROM users u, logs l WHERE u.usrid=$1 AND u.usrid=l.usrid
    AND l.date = $2;
EXECUTE usrrptplan(1, current_date);
   
```

<div class="pgContent"><p>

   Dans cet exemple, notez que le type de données du deuxième paramètre n'est
   pas indiqué, donc il est déduit du contexte dans lequel
   <code class="literal">$2</code> est utilisé.
  </p></div>

## Compatibilité { id="id-1.9.3.159.10" }

<div class="pgContent"><p>
   Le standard SQL inclut une instruction <code class="command">PREPARE</code> mais il
   est seulement utilisé en SQL embarqué. Cette version de l'instruction
   <code class="command">PREPARE</code> utilise aussi une syntaxe quelque peu différente.
  </p></div>

## Voir aussi { id="id-1.9.3.159.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-deallocate.html" title="DEALLOCATE"><span class="refentrytitle">DEALLOCATE</span></a>, <a class="xref" href="sql-execute.html" title="EXECUTE"><span class="refentrytitle">EXECUTE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-notify.html" title="NOTIFY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> NOTIFY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-prepare.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION">PREPARE TRANSACTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-prepare.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/prepare.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
