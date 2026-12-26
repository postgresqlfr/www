<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_cursor_open_with_args</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-cursor-open.html" title="SPI_cursor_open" /><link rel="next" href="spi-spi-cursor-open-with-paramlist.html" title="SPI_cursor_open_with_paramlist" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_open_with_args</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-cursor-open.html" title="SPI_cursor_open">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-open-with-paramlist.html" title="SPI_cursor_open_with_paramlist">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_cursor_open </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_open_with_paramlist</td></tr></table></div><div class="refentry" id="SPI-SPI-CURSOR-OPEN-WITH-ARGS"><div class="titlepage"></div><a id="id-1.8.12.8.20.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_cursor_open_with_args</span></h2><p>SPI_cursor_open_with_args — ouvre un curseur en utilisant une requête et des paramètres</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
Portal SPI_cursor_open_with_args(const char *<em class="parameter"><code>name</code></em>,
                                 const char *<em class="parameter"><code>command</code></em>,
                                 int <em class="parameter"><code>nargs</code></em>, Oid *<em class="parameter"><code>argtypes</code></em>,
                                 Datum *<em class="parameter"><code>values</code></em>, const char *<em class="parameter"><code>nulls</code></em>,
                                 bool <em class="parameter"><code>read_only</code></em>, int <em class="parameter"><code>cursorOptions</code></em>)
                    </pre></div><div class="refsect1" id="id-1.8.12.8.20.5"><h2>Description</h2><p>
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
                    </p></div><div class="refsect1" id="id-1.8.12.8.20.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>name</code></em></code></span></dt><dd><p>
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
                       </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.20.7"><h2>Valeur de retour</h2><p>
                     Pointeur du portail contenant le curseur. Notez qu'il n'y a pas de convention
                     pour le renvoi des erreurs ; toute erreur sera rapportée par
                     <code class="function">elog</code>.
                    </p></div></div></div></body></html>