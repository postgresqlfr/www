---
title: "SPI_cursor_open_with_args"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_open_with_args</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-cursor-open-with-args.html">18</a> / <a href="../17/spi-spi-cursor-open-with-args.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-cursor-open-with-args.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="spi-spi-cursor-open.html" title="SPI_cursor_open"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_cursor_open</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="47.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/spi-spi-cursor-open-with-args.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-cursor-open-with-paramlist.html" title="SPI_cursor_open_with_paramlist">SPI_cursor_open_with_paramlist <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SPI-SPI-CURSOR-OPEN-WITH-ARGS"></a><div class="titlepage"></div><a id="id-1.8.12.8.20.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_cursor\_open\_with\_args</span>

<div class="pgContent"><p>SPI_cursor_open_with_args — ouvre un curseur en utilisant une requête et des paramètres</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
Portal SPI_cursor_open_with_args(const char *<em class="parameter"><code>name</code></em>,
                                 const char *<em class="parameter"><code>command</code></em>,
                                 int <em class="parameter"><code>nargs</code></em>, Oid *<em class="parameter"><code>argtypes</code></em>,
                                 Datum *<em class="parameter"><code>values</code></em>, const char *<em class="parameter"><code>nulls</code></em>,
                                 bool <em class="parameter"><code>read_only</code></em>, int <em class="parameter"><code>cursorOptions</code></em>)
                    </pre></div>

## Description { id="id-1.8.12.8.20.5" }

<div class="pgContent"><p>
                     <code class="function">SPI_cursor_open_with_args</code> initialise un curseur
                     (en interne, un portail) qui exécutera la requête spécifiée. La plupart des
                     paramètres ont la même signification que les paramètres correspondant de
                     <code class="function">SPI_prepare_cursor</code> et <code class="function">SPI_cursor_open</code>.
                    </p><p>
                     Pour une exécution seule, cette fonction sera préférée à
                     <code class="function">SPI_prepare_cursor</code> suivie de
                     <code class="function">SPI_cursor_open</code>. Si la même commande doit être exécutée
                     avec plusieurs paramètres différents, il n'y a pas de différences sur les
                     deux méthodes, la replanification a un coût, mais bénéficie de plans
                     personnalisés.
                    </p><p>
                     Les données passées seront copiées dans le portail du curseur, donc elles
                     seront libérées alors que le curseur existe toujours.
                    </p></div>

## Arguments { id="id-1.8.12.8.20.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>name</code></em></code></span></dt><dd><p>
                        nom du portail, ou <code class="symbol">NULL</code> pour que le système sélectionne
                        un nom de lui-même
                       </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
                        chaîne de commande
                       </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>nargs</code></em></code></span></dt><dd><p>
                        nombre de paramètres en entrée (<code class="literal">$1</code>,
                        <code class="literal">$2</code>, etc.)
                       </p></dd><dt><span class="term"><code class="literal">Oid * <em class="parameter"><code>argtypes</code></em></code></span></dt><dd><p>
                        un tableau de longueur <em class="parameter"><code>nargs</code></em>, contenant les
                        <acronym class="acronym">OID</acronym> des types de données des paramètres
                       </p></dd><dt><span class="term"><code class="literal">Datum * <em class="parameter"><code>values</code></em></code></span></dt><dd><p>
                        un tableau de longueur <em class="parameter"><code>nargs</code></em>, contenant les valeurs
                        actuelles des paramètres
                       </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>nulls</code></em></code></span></dt><dd><p>
                        un tableau de longueur <em class="parameter"><code>nargs</code></em>, décrivant les
                        paramètres NULL
                       </p><p>
                        Si <em class="parameter"><code>nulls</code></em> vaut <code class="symbol">NULL</code>, alors
                        <code class="function">SPI_cursor_open_with_args</code> suppose qu'aucun paramètre
                        n'est NULL. Dans le cas contraire, chaque entrée du tableau
                        <em class="parameter"><code>nulls</code></em> doit valoir <code class="literal">' '</code> si
                        le paramètre correspondant est non NULL et <code class="literal">'n'</code> si le
                        paramètre correspondant est NULL (dans ce dernier cas, la valeur réelle
                        de l'entrée <em class="parameter"><code>values</code></em> correspondante n'a pas
                        d'importance). Notez que <em class="parameter"><code>nulls</code></em> n'est pas une chaîne
                        de texte. C'est un tableau et, de ce fait, il n'a pas besoin d'un
                        caractère de fin <code class="literal">'\0'</code>.
                       </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
                        <code class="literal">true</code> pour une exécution en lecture seule
                       </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>cursorOptions</code></em></code></span></dt><dd><p>
                        masque de bits des options du curseur : zéro cause le comportement
                        par défaut
                       </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.20.7" }

<div class="pgContent"><p>
                     Pointeur du portail contenant le curseur. Notez qu'il n'y a pas de convention
                     pour le renvoi des erreurs ; toute erreur sera rapportée par
                     <code class="function">elog</code>.
                    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="spi-spi-cursor-open.html" title="SPI_cursor_open"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SPI_cursor_open</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spi-interface.html" title="47.1. Fonctions d&#x27;interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/spi-spi-cursor-open-with-args.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spi-spi-cursor-open-with-paramlist.html" title="SPI_cursor_open_with_paramlist">SPI_cursor_open_with_paramlist <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/spi-spi-cursor-open-with-args.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/spi.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
