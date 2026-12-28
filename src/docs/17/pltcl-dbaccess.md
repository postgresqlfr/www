---
title: "42.5. Accès à la base de données depuis PL/Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Accès à la base de données depuis PL/Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-dbaccess.html">18</a> / <strong>17</strong> / <a href="../16/pltcl-dbaccess.html">16</a> / <a href="../15/pltcl-dbaccess.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pltcl-global.html" title="42.4. Données globales avec PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 42.4. Données globales avec PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pltcl-dbaccess.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-trigger.html" title="42.6. Fonctions triggers en PL/Tcl">42.6. Fonctions triggers en PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 42\.5\. Accès à la base de données depuis PL/Tcl { id="PLTCL-DBACCESS" }

<div class="pgContent"><p>
   Dans cette section, nous suivons la convention Tcl habituelle pour
   l'utilisation des points d'interrogation, plutôt que les crochets, pour
   indiquer un élément optionnel dans un synopsis de syntaxe.  Les commandes
   suivantes sont disponibles pour accéder à la base de données depuis le corps
   d'une fonction PL/Tcl :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal"><code class="function">spi_exec</code> ?<span class="optional">-count <em class="replaceable"><code>n</code></em></span>? ?<span class="optional">-array <em class="replaceable"><code>name</code></em></span>? <em class="replaceable"><code>command</code></em> ?<span class="optional"><em class="replaceable"><code>loop-body</code></em></span>?</code></span></dt><dd><p>
       Exécute une commande SQL donnée en tant que chaîne. Une erreur dans la
       commande lève une erreur. Sinon, la valeur de retour de
       <code class="function">spi_exec</code> est le nombre de lignes intéressées dans
       le processus (sélection, insertion, mise à jour ou suppression) par la
       commande ou zéro si la commande est une instruction utilitaire. De plus,
       si la commande est une instruction <code class="command">SELECT</code>, les valeurs des
       données sélectionnées sont placées dans des variables Tcl décrites
       ci-dessous.
      </p><p>
       La valeur optionnelle <code class="literal">-count</code> indique à
       <code class="function">spi_exec</code> d'arrêter une fois que
       <em class="replaceable"><code>n</code></em> lignes ont été récupérées, tout comme si la
       requête incluait une clause <code class="literal">LIMIT</code>. Si
       <em class="replaceable"><code>n</code></em> vaut zéro, la requête est exécutée jusqu'à
       sa fin, tout comme si <code class="literal">-count</code> était omis.
      </p><p>
       Si la commande est une instruction <code class="command">SELECT</code>, les
       valeurs des colonnes de résultat sont placées dans les variables Tcl
       nommées d'après les colonnes. Si l'option <code class="literal">-array</code>
       est donnée, les valeurs de colonnes sont stockées à la place dans les
       éléments d'un tableau associatif nommé, les noms des colonnes étant
       utilisés comme index du tableau. De plus, le numéro de ligne courant
       dans le résultat (en commençant par zéro) est enregistré dans
       l'élément de tableau nommé <span class="quote">« <span class="quote"><code class="literal">.tupno</code></span> »</span>,
       sauf si ce nom est utilisé comme nom de colonne dans le résultat.
      </p><p>
       Si la commande est une instruction <code class="command">SELECT</code> et
       qu'aucun script <em class="replaceable"><code>loop-body</code></em> n'est donné,
       alors seule la première ligne de résultats est stockée dans des
       variables Tcl ou des éléments de tableau ; les lignes suivantes
       sont ignorées. Aucun stockage n'intervient si la requête ne renvoie
       pas de ligne (ce cas est détectable avec le résultat de la fonction
       <code class="function">spi_exec</code>). Par exemple :

       </p><pre class="programlisting">spi_exec "SELECT count(*) AS cnt FROM pg_proc"
       </pre><p>

       initialisera la variable Tcl <code class="literal">$cnt</code> avec le nombre de
       lignes dans le catalogue système <code class="structname">pg_proc</code>.
      </p><p>
       Si l'argument <em class="replaceable"><code>loop-body</code></em> optionnel est donné, il existe un
       morceau de script Tcl qui est exécuté une fois pour chaque ligne du
       résultat de la requête (<em class="replaceable"><code>loop-body</code></em> est ignoré si la
       commande donnée n'est pas un <code class="command">SELECT</code>). Les valeurs des
       colonnes de la ligne actuelle sont stockées dans des variables Tcl avant
       chaque itération. Par exemple :

       </p><pre class="programlisting">spi_exec -array C "SELECT * FROM pg_class" {
    elog DEBUG "have table $C(relname)"
}
       </pre><p>

       affichera un message de trace pour chaque ligne de <code class="literal">pg_class</code>.
       Cette fonctionnalité travaille de façon similaire aux autres
       constructions de boucles de Tcl ; en particulier,
       <code class="literal">continue</code> et <code class="literal">break</code> fonctionnent de la même façon
       à l'intérieur de <em class="replaceable"><code>loop-body</code></em>.
      </p><p>
       Si une colonne d'un résultat de la requête est NULL, la variable cible
       est <span class="quote">« <span class="quote">dés-initialisée</span> »</span> plutôt qu'initialisée.
      </p></dd><dt><span class="term"><code class="function">spi_prepare</code> <em class="replaceable"><code>query</code></em> <em class="replaceable"><code>typelist</code></em></span></dt><dd><p>
       Prépare et sauvegarde un plan de requête pour une exécution future. Le
       plan sauvegardé sera conservé pour la durée de la session
       actuelle.<a id="id-1.8.9.9.2.1.2.2.1.1" class="indexterm"></a>
      </p><p>
       La requête peut utiliser des paramètres, c'est-à-dire des emplacements
       pour des valeurs à fournir lorsque le plan sera réellement exécuté. Dans
       la chaîne de requête, faites référence aux paramètres avec les symboles
       <code class="literal">$1</code> ...
       <code class="literal">$<em class="replaceable"><code>n</code></em></code>. Si la requête utilise
       les paramètres, les noms des types de paramètre doivent être donnés dans
       une liste Tcl (écrivez une liste vide pour
       <em class="replaceable"><code>typelist</code></em> si aucun paramètre n'est utilisé).
      </p><p>
       La valeur de retour de <code class="function">spi_prepare</code> est
       l'identifiant de la requête à utiliser dans les appels suivants à
       <code class="function">spi_execp</code>. Voir <code class="function">spi_execp</code> pour
       un exemple.
      </p></dd><dt><span class="term"><code class="literal"><code class="function">spi_execp</code> ?<span class="optional">-count <em class="replaceable"><code>n</code></em></span>? ?<span class="optional">-array <em class="replaceable"><code>name</code></em></span>? ?<span class="optional">-nulls <em class="replaceable"><code>string</code></em></span>? <em class="replaceable"><code>queryid</code></em> ?<span class="optional"><em class="replaceable"><code>value-list</code></em></span>? ?<span class="optional"><em class="replaceable"><code>loop-body</code></em></span>?</code></span></dt><dd><p>
       Exécute une requête préparée précédemment avec <code class="function">spi_prepare</code>.
       <em class="replaceable"><code>queryid</code></em> est l'identifiant renvoyé par
       <code class="function">spi_prepare</code>. Si la requête fait référence à des
       paramètres, une liste de valeurs (<em class="replaceable"><code>value-list</code></em>)
       doit être fournie. C'est une liste Tcl des valeurs réelles des
       paramètres. La liste doit être de la même longueur que la liste de types
       de paramètres donnée précédemment lors de l'appel à
       <code class="function">spi_prepare</code>. Oubliez-la si la requête n'a pas de
       paramètres.
      </p><p>
       La valeur optionnelle pour <code class="literal">-nulls</code> est une chaîne d'espaces
       et de caractères <code class="literal">'n'</code> indiquant à
       <code class="function">spi_execp</code> les paramètres nuls. Si indiqué, elle doit
       avoir exactement la même longueur que
       <em class="replaceable"><code>value-list</code></em>. Si elle est omise, toutes les
       valeurs de paramètres sont non NULL.
      </p><p>
       Sauf si la requête et ses paramètres sont spécifiés,
       <code class="function">spi_execp</code> fonctionne de la même façon que
       <code class="function">spi_exec</code>. Les options <code class="literal">-count</code>,
       <code class="literal">-array</code> et <em class="replaceable"><code>loop-body</code></em> sont
       identiques. Du coup, la valeur du résultat l'est aussi.
      </p><p>
       Voici un exemple d'une fonction PL/Tcl utilisant un plan préparé :

       </p><pre class="programlisting">CREATE FUNCTION t1_count(integer, integer) RETURNS integer AS $$
    if {![ info exists GD(plan) ]} {
        # prépare le plan sauvegardé au premier appel
        set GD(plan) [ spi_prepare \
                "SELECT count(*) AS cnt FROM t1 WHERE num &gt;= \$1 AND num &lt;= \$2" \
                [ list int4 int4 ] ]
    }
    spi_execp -count 1 $GD(plan) [ list $1 $2 ]
    return $cnt
$$ LANGUAGE pltcl;
       </pre><p>

       Nous avons besoin des antislashs à l'intérieur de la chaîne de la
       requête passée à <code class="function">spi_prepare</code> pour s'assurer que les
       marqueurs <code class="literal">$<em class="replaceable"><code>n</code></em></code> sont passés
       au travers de <code class="function">spi_prepare</code> sans transformation et ne sont
       pas remplacés avec la substitution de variables de Tcl.
      </p></dd><dt><span class="term"><code class="function">subtransaction</code> <em class="replaceable"><code>command</code></em></span></dt><dd><p>
       Le script Tcl contenu dans <em class="replaceable"><code>command</code></em> est
       exécuté à l'intérieur d'une sous-transaction SQL. Si le script renvoie
       une erreur, la sous-transaction entière est annulée avant de renvoyer
       une erreur au code Tcl appelant. Voir <a class="xref" href="pltcl-subtransactions.html" title="42.9. Sous-transactions explicites dans PL/Tcl">Section 42.9</a> pour plus de détails et un exemple.
      </p></dd><dt><span class="term"><code class="function">quote</code> <em class="replaceable"><code>string</code></em></span></dt><dd><p>
       Double toutes les occurrences de guillemet simple et d'antislash
       dans la chaîne donnée. Ceci peut être utilisé pour mettre entre
       guillemets des chaînes de façon sûr et pour qu'elles puissent être
       insérées dans des commandes SQL passées à <code class="function">spi_exec</code>
       ou <code class="function">spi_prepare</code>. Par exemple, pensez à une
       chaîne de commande SQL comme :

       </p><pre class="programlisting">"SELECT '$val' AS ret"
       </pre><p>

       où la variable Tcl <code class="literal">val</code> contient actuellement le mot
       <code class="literal">doesn't</code>. Ceci finirait avec la chaîne de
       commande :

       </p><pre class="programlisting">SELECT 'doesn't' AS ret
       </pre><p>

       qui va causer une erreur d'analyse lors de
       <code class="function">spi_exec</code> ou de
       <code class="function">spi_prepare</code>. Pour fonctionner correctement, la
       commande soumise devrait contenir :

       </p><pre class="programlisting">SELECT 'doesn''t' AS ret
       </pre><p>

       qui peut-être créé avec PL/Tcl en utilisant :

       </p><pre class="programlisting">"SELECT '[ quote $val ]' AS ret"
       </pre><p>

       Un avantage de <code class="function">spi_execp</code> est que vous n'avez pas à
       mettre entre guillemets des valeurs de paramètres comme ceux-ci car les
       paramètres ne sont jamais analysés comme faisant partie de la chaîne de
       la commande SQL.
      </p></dd><dt><span class="term">
      <code class="function">elog</code> <em class="replaceable"><code>level</code></em> <em class="replaceable"><code>msg</code></em>
      <a id="id-1.8.9.9.2.1.6.1.4" class="indexterm"></a>
     </span></dt><dd><p>
       Émet une trace ou un message d'erreur. Les niveaux possibles sont
       <code class="literal">DEBUG</code>, <code class="literal">LOG</code>, <code class="literal">INFO</code>,
       <code class="literal">NOTICE</code>, <code class="literal">WARNING</code>, <code class="literal">ERROR</code> et
       <code class="literal">FATAL</code>. <code class="literal">ERROR</code> élève
       une condition d'erreur ; si elle n'est pas récupérée par le code
       Tcl, l'erreur est propagée à la requête appelante, causant l'annulation
       de la transaction ou sous-transaction en cours. Ceci est en fait
       identique à la commande <code class="literal">error</code>. <code class="literal">FATAL</code>
       annule la transaction et fait que la session courante s'arrête (il
       n'existe probablement aucune raison d'utiliser ce niveau d'erreur dans
       les fonctions PL/Tcl mais il est fourni pour que tous les messages
       soient tout de même disponibles). Les autres niveaux génèrent seulement
       des messages de niveaux de priorité différent. Le fait que les
       messages d'un niveau de priorité particulier sont reportés au client,
       écrit dans les journaux du serveur ou les deux à la fois, est contrôlé
       par les variables de configuration <a class="xref" href="runtime-config-logging.html#GUC-LOG-MIN-MESSAGES">log_min_messages</a>
       et <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a>. Voir le <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> et <a class="xref" href="pltcl-error-handling.html" title="42.8. Gestion des erreurs avec PL/Tcl">Section 42.8</a>
       pour plus d'informations.
      </p></dd></dl></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pltcl-global.html" title="42.4. Données globales avec PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 42.4. Données globales avec PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pltcl-dbaccess.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-trigger.html" title="42.6. Fonctions triggers en PL/Tcl">42.6. Fonctions triggers en PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/pltcl-dbaccess.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pltcl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
