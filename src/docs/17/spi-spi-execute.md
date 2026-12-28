---
title: "SPI_execute"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-execute.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-execute.html">16</a> / <a href="../15/spi-spi-execute.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="spi-spi-finish.html" title="SPI_finish"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_finish</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="45.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/spi-spi-execute.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-exec.html" title="SPI_exec">SPI_exec <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SPI-SPI-EXECUTE"></a><div class="titlepage"></div><a id="id-1.8.12.8.4.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_execute</span>

<div class="pgContent"><p>SPI_execute — exécute une commande</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_execute(const char * <em class="parameter"><code>command</code></em>, bool <em class="parameter"><code>read_only</code></em>, long <em class="parameter"><code>count</code></em>)
      </pre></div>

## Description { id="id-1.8.12.8.4.5" }

<div class="pgContent"><p>
       <code class="function">SPI_exec</code> lance la commande SQL spécifiée
       pour <em class="parameter"><code>count</code></em> lignes. Si <em class="parameter"><code>read_only</code></em>
       est <code class="literal">true</code>, la commande doit être en lecture seule et la surcharge
       de l'exécution est quelque peu réduite.
      </p><p>
       Cette fonction ne devrait être appelée qu'à partir d'une fonction C connectée.
      </p><p>
       Si <em class="parameter"><code>count</code></em> vaut zéro, alors la commande est exécutée
       pour toutes les lignes auxquelles elle s'applique. Si
       <em class="parameter"><code>count</code></em> est supérieur à 0, alors pas plus de
       <em class="parameter"><code>count</code></em> lignes seront récupérées. L'exécution s'arrêtera
       quand le compte est atteint, un peu comme l'ajout d'une clause
       <code class="literal">LIMIT</code> à une requête. Par exemple :
       </p><pre class="programlisting">SPI_execute("SELECT * FROM foo", true, 5);
       </pre><p>
       récupérera 5 lignes tout au plus à partir de la table. Notez qu'une telle
       limite n'est efficace qu'à partir du moment où la requête renvoie des lignes.
       Par exemple :
       </p><pre class="programlisting"> SPI_execute("INSERT INTO foo SELECT * FROM bar", false, 5);
       </pre><p>
       insérera toutes les lignes de <code class="structname">bar</code>, en ignorant le
       paramètre <em class="parameter"><code>count</code></em>. Cependant, avec
       </p><pre class="programlisting">SPI_execute("INSERT INTO foo SELECT * FROM bar RETURNING *", false, 5);
       </pre><p>
       au plus cinq lignes seront insérées car l'exécution s'arrêtera après la
       cinquième ligne renvoyée par <code class="literal">RETURNING</code>.
      </p><p>
       Vous pourriez passer plusieurs commandes dans une chaîne.
       <code class="function">SPI_execute</code> renvoie le résultat pour la dernière
       commande exécutée. La limite <em class="parameter"><code>count</code></em> s'applique à
       chaque commande séparément (même si seul le dernier résultat sera renvoyé).
       La limite n'est pas appliquée à toute commande cachée générée par les règles.
      </p><p>
       Quand <em class="parameter"><code>read_only</code></em> vaut <code class="literal">false</code>,
       <code class="function">SPI_execute</code> incrémente le compteur de la commande
       et calcule une nouvelle <em class="firstterm">image</em> avant d'exécuter chaque
       commande dans la chaîne. L'image n'est pas réellement modifiée si le
       niveau d'isolation de la transaction en cours est
       <code class="literal">SERIALIZABLE</code> ou <code class="literal">REPEATABLE READ</code> mais, en mode
       <code class="literal">READ COMMITTED</code>, la mise
       à jour de l'image permet à chaque commande de voir les résultats des
       transactions nouvellement validées à partir des autres sessions. Ceci est
       essentiel pour un comportement cohérent quand les commandes modifient la
       base de données.
      </p><p>
       Quand <em class="parameter"><code>read_only</code></em> vaut <code class="literal">true</code>,
       <code class="function">SPI_execute</code> ne met à jour ni l'image ni le compteur de
       commandes, et il autorise seulement les commandes <code class="command">SELECT</code> dans
       la chaîne des commandes. Elles sont exécutées en utilisant l'image
       précédemment établie par la requête englobante. Ce mode d'exécution est
       un peu plus rapide que le mode lecture/écriture à cause de l'élimination
       de la surcharge par commande. Il autorise aussi directement la construction
       des fonctions <em class="firstterm">stable</em>  comme les exécutions successives
       utiliseront toutes la même image, il n'y aura aucune modification dans les
       résultats.
      </p><p>
       Il n'est généralement pas conseillé de mixer les commandes en lecture
       seule et les commandes en lecture/écriture à l'intérieur d'une seule
       fonction utilisant SPI ; ceci pourrait causer un comportement portant
       confusion car les requêtes en mode lecture seule devraient ne pas voir les
       résultats de toute mise à jour de la base de données effectuées par les
       requêtes en lecture/écriture.
      </p><p>
       Le nombre réel de lignes pour lesquelles la (dernière) commande a été
       lancée
       est retourné dans la variable globale <code class="varname">SPI_processed</code>.
       Si la valeur de retour de la fonction est <code class="symbol">SPI_OK_SELECT</code>,
       <code class="symbol">SPI_OK_INSERT_RETURNING</code>,
       <code class="symbol">SPI_OK_DELETE_RETURNING</code>,
       <code class="symbol">SPI_OK_UPDATE_RETURNING</code> ou
       <code class="symbol">SPI_OK_MERGE_RETURNING</code>, alors vous pouvez utiliser le
       pointeur global <code class="literal">SPITupleTable *SPI_tuptable</code> pour
       accéder aux lignes de résultat. Quelques commandes (comme
       <code class="command">EXPLAIN</code>) renvoient aussi des ensembles de lignes et
       <code class="literal">SPI_tuptable</code> contiendra aussi le résultat dans ces cas.
       Certaines commandes utilitaires (<code class="command">COPY</code>, <code class="command">CREATE
        TABLE AS</code>) ne renvoient pas un ensemble de lignes, donc
       <code class="literal">SPI_tuptable</code> est NULL, mais elles renvoient malgré tout
       le nombre de lignes traitées dans <code class="varname">SPI_processed</code>.
      </p><p>
       La structure <code class="structname">SPITupleTable</code> est définie
       comme suit :
       </p><pre class="programlisting">+typedef struct SPITupleTable
 {
    /* Membres publics */
    TupleDesc   tupdesc;        /* descripteur de ligne */
    HeapTuple  *vals;           /* tableau de lignes */
    uint64      numvals;        /* nombre de lignes valides */

    /* Membres privés, non destinés aux appelants externes */
    uint64      alloced;        /* longueur alloué au tableau de valeurs */
    MemoryContext tuptabcxt;    /* contexte mémoire de la table résultante */
    slist_node  next;           /* lien pour la mécanique interne */
    SubTransactionId subid;     /* sous-transaction dans laquelle le tuptable a été créé */
 } SPITupleTable;
       </pre><p>
       Les champs <code class="structfield">tupdesc</code>,
       <code class="structfield">vals</code>, et <code class="structfield">numvals</code>
       peuvent être utilisés par les appelants SPI ; les champs restants
       sont internes. <code class="structfield">vals</code> est un tableau de
       pointeurs vers des lignes. Le nombre de lignes est donné par
       <code class="structfield">numvals</code> (pour des raisons un peu
       historiques, ce nombre est aussi renvoyé dans
       <code class="varname">SPI_processed</code>). <code class="structfield">tupdesc</code>
       est un descripteur de ligne que vous pouvez passer aux fonctions SPI
       qui traitent des lignes.
      </p><p>
       <code class="function">SPI_finish</code> libère tous les
       <code class="structname">SPITupleTable</code>s allouées pendant la fonction C
       courante. Vous pouvez libérer une table de résultats donnée plus tôt, si vous
       en avez terminé avec elle, en appelant <code class="function">SPI_freetuptable</code>.
      </p></div>

## Arguments { id="id-1.8.12.8.4.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
          chaîne contenant la commande à exécuter
         </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
          <code class="literal">true</code> en cas d'exécution en lecture seule
         </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
          nombre maximum de lignes à traiter ou <code class="literal">0</code> pour aucune
          limite
         </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.4.7" }

<div class="pgContent"><p>
       Si l'exécution de la commande a réussi, alors l'une des
       valeurs (positives) suivantes sera renvoyée :

       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OK_SELECT</code></span></dt><dd><p>
           si un <code class="command">SELECT</code> (mais pas <code class="command">SELECT
            INTO</code>) a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_SELINTO</code></span></dt><dd><p>
           si un <code class="command">SELECT INTO</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_INSERT</code></span></dt><dd><p>
           si un <code class="command">INSERT</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_DELETE</code></span></dt><dd><p>
           si un <code class="command">DELETE</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_UPDATE</code></span></dt><dd><p>
           si un <code class="command">UPDATE</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_MERGE</code></span></dt><dd><p>
           si un <code class="command">MERGE</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_INSERT_RETURNING</code></span></dt><dd><p>
           si un <code class="command">INSERT RETURNING</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_DELETE_RETURNING</code></span></dt><dd><p>
           si un <code class="command">DELETE RETURNING</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_UPDATE_RETURNING</code></span></dt><dd><p>
           si un <code class="command">UPDATE RETURNING</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_MERGE_RETURNING</code></span></dt><dd><p>
           si un <code class="command">MERGE RETURNING</code> a été lancé
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_UTILITY</code></span></dt><dd><p>
           si une commande utilitaire (c'est-à-dire <code class="command">CREATE TABLE</code>)
           a été lancée
          </p></dd><dt><span class="term"><code class="symbol">SPI_OK_REWRITTEN</code></span></dt><dd><p>
           si la commande a été réécrite dans un autre style de commande
           (c'est-à-dire que <code class="command">UPDATE</code> devient un
           <code class="command">INSERT</code>) par une <a class="link" href="rules.html" title="Chapitre 39. Système de règles">règle</a>.
          </p></dd></dl></div><p>
      </p><p>
       Sur une erreur, l'une des valeurs négatives suivantes est renvoyée :

       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_ERROR_ARGUMENT</code></span></dt><dd><p>
           si <em class="parameter"><code>command</code></em> est <code class="symbol">NULL</code> ou
           <em class="parameter"><code>count</code></em> est inférieur à 0
          </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_COPY</code></span></dt><dd><p>
           si <code class="command">COPY TO stdout</code> ou <code class="command">COPY FROM stdin</code>
           ont été tentés
          </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_TRANSACTION</code></span></dt><dd><p>
           Si une commande de manipulation de transaction a été
           tentée
           (<code class="command">BEGIN</code>,
           <code class="command">COMMIT</code>,
           <code class="command">ROLLBACK</code>,
           <code class="command">SAVEPOINT</code>,
           <code class="command">PREPARE TRANSACTION</code>,
           <code class="command">COMMIT PREPARED</code>,
           <code class="command">ROLLBACK PREPARED</code>
           ou toute variante de ces dernières)
          </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_OPUNKNOWN</code></span></dt><dd><p>
           si le type de commande est inconnu (ce qui ne devrait pas arriver)
          </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_UNCONNECTED</code></span></dt><dd><p>
           si appel à partir d'une fonction C non connectée
          </p></dd></dl></div><p>
      </p></div>

## Notes { id="id-1.8.12.8.4.8" }

<div class="pgContent"><p>
       Toutes les fonctions d'exécution de requêtes SPI changent à la fois
       <code class="varname">SPI_processed</code> et
       <code class="varname">SPI_tuptable</code> (juste le pointeur, pas le contenu
       de la structure).  Sauvegardez ces deux variables globales dans des variables
       locales de fonctions C si vous voulez accéder à la table des résultats de
       <code class="function">SPI_execute</code> ou d'une fonction d'exécution de requêtes
       sur plusieurs appels.
      </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="spi-spi-finish.html" title="SPI_finish"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_finish</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="45.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/spi-spi-execute.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-exec.html" title="SPI_exec">SPI_exec <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/spi-spi-execute.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/spi.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
