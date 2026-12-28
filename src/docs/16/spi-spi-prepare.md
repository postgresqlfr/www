---
title: "SPI_prepare"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_prepare</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-prepare.html">18</a> / <a href="../17/spi-spi-prepare.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-prepare.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="spi-spi-execute-with-args.html" title="SPI_execute_with_args"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_execute_with_args</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="47.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/spi-spi-prepare.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-prepare-cursor.html" title="SPI_prepare_cursor">SPI_prepare_cursor <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SPI-SPI-PREPARE"></a><div class="titlepage"></div><a id="id-1.8.12.8.8.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_prepare</span>

<div class="pgContent"><p>SPI_prepare — prépare une instruction sans l'exécuter tout de
         suite</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SPIPlanStr SPI_prepare(const char * <em class="parameter"><code>command</code></em>, int <em class="parameter"><code>nargs</code></em>, Oid * <em class="parameter"><code>argtypes</code></em>)
        </pre></div>

## Description { id="id-1.8.12.8.8.5" }

<div class="pgContent"><p>
         <code class="function">SPI_prepare</code> crée et retourne une requête préparée
         pour la commande spécifiée mais ne lance pas la commande.
         La requête préparée peut être appelée plusieurs fois en utilisant
         <code class="function">SPI_execute_plan</code>.
        </p><p>
         Lorsque la même commande ou une commande semblable doit être lancée à
         plusieurs reprises, il est généralement avantageux de réaliser une
         analyse du plan d'exécution une fois et de réutiliser le plan
         d'exécution pour la commande.
         <code class="function">SPI_prepare</code> convertit une chaîne de commande en une
         requête préparée qui encapsule le résultat de l'analyse du plan. La
         requête préparée fournit aussi une place pour mettre en cache un plan
         d'exécution s'il s'avère que la génération d'un plan personnalisé pour
         chaque exécution n'est pas utile.
        </p><p>
         Une commande préparée peut être généralisée en utilisant les paramètres
         (<code class="literal">$1</code>, <code class="literal">$2</code>, etc.) en lieu et place de ce qui serait des
         constantes dans une commande normale. Les valeurs actuelles des paramètres
         sont alors spécifiées lorsque <code class="function">SPI_executeplan</code> est appelée.
         Ceci permet à la commande préparée d'être utilisée sur une plage plus grande
         de situations que cela ne serait possible sans paramètres.
        </p><p>
         La requête renvoyée par <code class="function">SPI_prepare</code> ne peut être utilisé
         que dans l'invocation courante de la fonction C puisque
         <code class="function">SPI_finish</code> libère la mémoire allouée pour la requête.
         Mais l'instruction peut être sauvegardée plus longtemps par l'utilisation des
         fonctions <code class="function">SPI_keepplan</code> ou <code class="function">SPI_saveplan</code>.
        </p></div>

## Arguments { id="id-1.8.12.8.8.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
            chaîne contenant la commande à planifier
           </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>nargs</code></em></code></span></dt><dd><p>
            nombre de paramètres d'entrée (<code class="literal">$1</code>, <code class="literal">$2</code>, etc.)
           </p></dd><dt><span class="term"><code class="literal">Oid * <em class="parameter"><code>argtypes</code></em></code></span></dt><dd><p>
            pointeur vers un tableau contenant les <acronym class="acronym">OID</acronym>
            des types de données des paramètres
           </p></dd></dl></div></div>

## Valeurs de retour { id="id-1.8.12.8.8.7" }

<div class="pgContent"><p>
         <code class="function">SPI_prepare</code> retourne un pointeur non nul vers un
         plan d'exécution. En cas d'erreur, <code class="symbol">NULL</code> sera retourné
         et <code class="varname">SPI_result</code> sera positionnée à un des mêmes codes
         d'erreur utilisés par <code class="function">SPI_execute</code> sauf qu'il
         est positionné à <code class="symbol">SPI_ERROR_ARGUMENT</code> si
         <em class="parameter"><code>command</code></em> est <code class="symbol">NULL</code> ou si
         <em class="parameter"><code>nargs</code></em> est inférieur à 0 ou si <em class="parameter"><code>nargs</code></em> est
         supérieur à 0 et <em class="parameter"><code>typesargs</code></em> est <code class="symbol">NULL</code>.
        </p></div>

## Notes { id="id-1.8.12.8.8.8" }

<div class="pgContent"><p>
         Si aucun paramètre n'est défini, un plan générique sera créé lors de la
         première utilisation de <code class="function">SPI_execute_plan</code>, et utilisé
         aussi pour toutes les exécutions suivantes. Si des paramètres sont fournis,
         les premières utilisations de <code class="function">SPI_execute_plan</code> génèreront
         des plans personnalisés qui sont spécifiques aux valeurs fournies pour les
         paramètres. Après suffisamment d'utilisation de la même requête préparée,
         <code class="function">SPI_execute_plan</code> construira un plan générique et, si
         ce n'est pas beaucoup plus coûteux que les plans personnalisés, cette fonction
         commencera à utiliser le plan générique au lieu de re-planifier à chaque fois.
         Si le comportement par défaut n'est pas tenable, vous pouvez le modifier en
         passant le drapeau <code class="literal">CURSOR_OPT_GENERIC_PLAN</code> ou
         <code class="literal">CURSOR_OPT_CUSTOM_PLAN</code> à
         <code class="function">SPI_prepare_cursor</code> pour forcer l'utilisation,
         respectivement, de plans génériques ou personnalisés.
        </p><p>
         Bien que le but principal d'une requête préparée est d'éviter les étapes
         d'analyse et de planification d'une requête,
         <span class="productname">PostgreSQL</span> forcera l'analyse et la planification
         de la requête avant de l'utiliser quand les objets de la base utilisés
         dans la requête ont subi des changements de définition (à partir de
         requêtes DDL) depuis la dernière utilisation de la requête préparée. De
         plus, si la valeur de <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> change d'une
         exécution à une autre, la requête sera de nouveau planifiée en utilisant
         le nouveau <code class="varname">search_path</code> (ce dernier comportement est une
         nouveauté de la version 9.3 de <span class="productname">PostgreSQL</span>). Voir
         <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a> pour plus d'informations sur le comportement
         des requêtes préparées.
        </p><p>
         Cette fonction doit seulement être appelée à partir d'une fonction C connectée.
        </p><p>
         <code class="type">SPIPlanPtr</code> est déclaré comme un pointeur vers un type de
         structure opaque dans <code class="filename">spi.h</code>. Il est déconseillé d'essayer
         d'accéder à son contenu directement car cela rend votre code plus fragile aux
         futures versions de <span class="productname">PostgreSQL</span>.
        </p><p>
         Le nom <code class="type">SPIPlanPtr</code> est historique principalement car la structure
         des données ne contient plus nécessairement un plan d'exécution.
        </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="spi-spi-execute-with-args.html" title="SPI_execute_with_args"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_execute_with_args</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="47.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/spi-spi-prepare.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-prepare-cursor.html" title="SPI_prepare_cursor">SPI_prepare_cursor <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/spi-spi-prepare.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/spi.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
