<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_execute_with_args</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-execute-extended.html" title="SPI_execute_extended" /><link rel="next" href="spi-spi-prepare.html" title="SPI_prepare" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute_with_args</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execute-extended.html" title="SPI_execute_extended">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-prepare.html" title="SPI_prepare">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execute_extended </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_prepare</td></tr></table></div><div class="refentry" id="SPI-SPI-EXECUTE-WITH-ARGS"><div class="titlepage"></div><a id="id-1.8.12.8.7.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_execute_with_args</span></h2><p>SPI_execute_with_args — exécute une commande avec des paramètres hors ligne</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
int SPI_execute_with_args(const char *<em class="parameter"><code>command</code></em>,
                          int <em class="parameter"><code>nargs</code></em>, Oid *<em class="parameter"><code>argtypes</code></em>,
                          Datum *<em class="parameter"><code>values</code></em>, const char *<em class="parameter"><code>nulls</code></em>,
                          bool <em class="parameter"><code>read_only</code></em>, long <em class="parameter"><code>count</code></em>)
        </pre></div><div class="refsect1" id="id-1.8.12.8.7.5"><h2>Description</h2><p>
         <code class="function">SPI_execute_with_args</code> exécute une commande qui pourrait
         inclure des références à des paramètres fournis en externe. Le texte de
         commande fait référence à un paramètre avec
         <code class="literal">$<em class="replaceable"><code>n</code></em></code> et l'appel spécifie les
         types et valeurs des données pour chaque symbole de ce type.
         <em class="parameter"><code>read_only</code></em> et <em class="parameter"><code>count</code></em> ont la
         même interprétation que dans <code class="function">SPI_execute</code>.
        </p><p>
         Le principal avantage de cette routine comparé à
         <code class="function">SPI_execute</code> est que les valeurs de données peuvent être
         insérées dans la commande sans mise entre guillemets et échappements, et donc
         avec beaucoup moins de risques d'attaques du type injection SQL.
        </p><p>
         Des résultats similaires peuvent être réalisés avec <code class="function">SPI_prepare</code>
         suivi par <code class="function">SPI_execute_plan</code> ; néanmoins, lors de
         l'utilisation de cette fonction, le plan de requête est toujours personnalisé avec les
         valeurs de paramètres spécifiques fournies. Pour une exécution simple, cette
         fonction doit être préférée. Si la même commande doit être exécutée avec
         plusieurs paramètres différents, chaque méthode peut être la plus rapide,
         le coût de la planification pouvant contrebalancer les bénéfices des plans
         personnalisés.
        </p></div><div class="refsect1" id="id-1.8.12.8.7.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
            chaîne de commande
           </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>nargs</code></em></code></span></dt><dd><p>
            nombre de paramètres en entrée (<code class="literal">$1</code>, <code class="literal">$2</code>, etc.)
           </p></dd><dt><span class="term"><code class="literal">Oid * <em class="parameter"><code>argtypes</code></em></code></span></dt><dd><p>
            un tableau de longueur <em class="parameter"><code>nargs</code></em>, contenant les
            <acronym class="acronym">OID</acronym> des types de données des paramètres
           </p></dd><dt><span class="term"><code class="literal">Datum * <em class="parameter"><code>values</code></em></code></span></dt><dd><p>
            un tableau de longueur <em class="parameter"><code>nargs</code></em>, containing des
            valeurs réelles des paramètres
           </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>nulls</code></em></code></span></dt><dd><p>
            un tableau décrivant les paramètres NULL
           </p><p>
            Si <em class="parameter"><code>nulls</code></em> vaut <code class="symbol">NULL</code>, alors
            <code class="function">SPI_execute_with_args</code> suppose qu'aucun paramètre
            n'est NULL. Dans le cas contraire, chaque entrée du tableau
            <em class="parameter"><code>nulls</code></em> doit valoir <code class="literal">' '</code> si
            le paramètre correspondant est non NULL et <code class="literal">'n'</code> si le
            paramètre correspondant est NULL (dans ce dernier cas, la valeur réelle
            de l'entrée <em class="parameter"><code>values</code></em> correspondante n'a pas
            d'importance). Notez que <em class="parameter"><code>nulls</code></em> n'est pas une chaîne
            de texte. C'est un tableau et, de ce fait, il n'a pas besoin d'un
            caractère de fin <code class="literal">'\0'</code>.
           </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
            <code class="literal">true</code> pour les exécutions en lecture seule
           </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
            nombre maximum de lignes à renvoyer ou <code class="literal">0</code> pour aucune
            limite
           </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.7.7"><h2>Valeur de retour</h2><p>
         La valeur de retour est identique à celle de <code class="function">SPI_execute</code>.
        </p><p>
         <code class="varname">SPI_processed</code> et
         <code class="varname">SPI_tuptable</code> sont configurés comme dans
         <code class="function">SPI_execute</code> en cas de succès.
        </p></div></div></div></body></html>