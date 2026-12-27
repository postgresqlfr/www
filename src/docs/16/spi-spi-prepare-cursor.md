---
title: "SPI_prepare_cursor"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_prepare_cursor</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-prepare-cursor.html">18</a> / <a href="../17/spi-spi-prepare-cursor.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-prepare-cursor.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-prepare.html" title="SPI_prepare">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-prepare-extended.html" title="SPI_prepare_extended">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_prepare </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_prepare_extended</td></tr></table></div><a id="SPI-SPI-PREPARE-CURSOR"></a><div class="titlepage"></div><a id="id-1.8.12.8.9.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_prepare\_cursor</span>

<div class="pgContent"><p>SPI_prepare_cursor — prépare une requête, sans l'exécuter pour l'instant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
SPIPlanPtr SPI_prepare_cursor(const char * <em class="parameter"><code>command</code></em>, int <em class="parameter"><code>nargs</code></em>, Oid * <em class="parameter"><code>argtypes</code></em>, int <em class="parameter"><code>cursorOptions</code></em>)
        </pre></div>

## Description { id="id-1.8.12.8.9.5" }

<div class="pgContent"><p>
         <code class="function">SPI_prepare_cursor</code> est identique à
         <code class="function">SPI_prepare</code>, sauf qu'il permet aussi la spécification
         du paramètre des <span class="quote">« <span class="quote">options du curseur</span> »</span> du planificateur. Il
         s'agit d'un champ de bits dont les valeurs sont indiquées dans
         <code class="filename">nodes/parsenodes.h</code> pour le champ
         <code class="structfield">options</code> de <code class="structname">DeclareCursorStmt</code>.
         <code class="function">SPI_prepare</code> utilise zéro pour les options du curseur.
        </p><p>
         Cette fonction est dépréciée en faveur de
         <code class="function">SPI_prepare_extended</code>.
        </p></div>

## Arguments { id="id-1.8.12.8.9.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
            chaîne commande
           </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>nargs</code></em></code></span></dt><dd><p>
            nombre de paramètres en entrée (<code class="literal">$1</code>, <code class="literal">$2</code>, etc.)
           </p></dd><dt><span class="term"><code class="literal">Oid * <em class="parameter"><code>argtypes</code></em></code></span></dt><dd><p>
            pointeur vers un tableau contenant l'<acronym class="acronym">OID</acronym> des types
            de données des paramètres
           </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>cursorOptions</code></em></code></span></dt><dd><p>
            champ de bits précisant les options du curseur ; zéro est le
            comportement par défaut
           </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.9.7" }

<div class="pgContent"><p>
         <code class="function">SPI_prepare_cursor</code> a les mêmes conventions pour la
         valeur de retour que <code class="function">SPI_prepare</code>.
        </p></div>

## Notes { id="id-1.8.12.8.9.8" }

<div class="pgContent"><p>
         Les bits utiles pour <em class="parameter"><code>cursorOptions</code></em> incluent
         <code class="symbol">CURSOR_OPT_NO_SCROLL</code>,
         <code class="symbol">CURSOR_OPT_FAST_PLAN</code>,
         <code class="symbol">CURSOR_OPT_GENERIC_PLAN</code> et
         <code class="symbol">CURSOR_OPT_CUSTOM_PLAN</code>. Notez en particulier que
         <code class="symbol">CURSOR_OPT_HOLD</code> est ignoré.
        </p></div>
