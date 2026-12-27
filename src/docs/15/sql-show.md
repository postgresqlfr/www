---
title: "SHOW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SHOW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-show.html">18</a> / <a href="../17/sql-show.html">17</a> / <a href="../16/sql-show.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-set-transaction.html" title="SET TRANSACTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-start-transaction.html" title="START TRANSACTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET TRANSACTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> START TRANSACTION</td></tr></table></div><a id="SQL-SHOW"></a><div class="titlepage"></div><a id="id-1.9.3.179.1" class="indexterm"></a></div>

## <span class="refentrytitle">SHOW</span>

<div class="pgContent"><p>SHOW — affiche la valeur d'un paramètre d'exécution</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SHOW <em class="replaceable"><code>nom</code></em>
SHOW ALL
  </pre></div>

## Description { id="id-1.9.3.179.5" }

<div class="pgContent"><p>
   <code class="command">SHOW</code> affiche la configuration courante des paramètres
   d'exécution. Ces variables peuvent être initialisées à l'aide de
   l'instruction <code class="command">SET</code>, par le fichier de configuration
   <code class="filename">postgresql.conf</code>, par la variable d'environnement
   <code class="envar">PGOPTIONS</code> (lors de l'utilisation de <span class="application">libpq</span> ou
   d'une application fondée sur <span class="application">libpq</span>), ou à l'aide
   d'options en ligne de commande lors du démarrage de <code class="command">postgres</code>. Voir
   <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> pour plus de détails.
  </p></div>

## Paramètres { id="id-1.9.3.179.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'un paramètre d'exécution. Les paramètres disponibles sont
      documentés dans <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> et sur la page de
      référence <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>. De plus, il
      existe quelques paramètres qui peuvent être affichés mais ne sont pas
      initialisables :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SERVER_VERSION</code></span></dt><dd><p>
          Affiche le numéro de version du serveur.
         </p></dd><dt><span class="term"><code class="literal">SERVER_ENCODING</code></span></dt><dd><p>
          Affiche l'encodage des caractères côté serveur. À
          ce jour, ce paramètre peut être affiché mais pas initialisé parce
          que l'encodage est déterminé au moment de la création de la base de
          données.
         </p></dd><dt><span class="term"><code class="literal">LC_COLLATE</code></span></dt><dd><p>
          Affiche la locale de la base de données pour le tri de
          texte. À ce jour, ce paramètre est affichable mais pas
          initialisé parce que la configuration est déterminée lors
          de la création de la base de données.
         </p></dd><dt><span class="term"><code class="literal">LC_CTYPE</code></span></dt><dd><p>
          Affiche la locale de la base de données pour la
          classification des caractères. À ce jour, ce paramètre peut être
          affiché mais pas initialisé parce que la configuration est déterminée
          lors de la création de la base de données.
         </p></dd><dt><span class="term"><code class="literal">IS_SUPERUSER</code></span></dt><dd><p>
          Vrai si le rôle courant a des droits de superutilisateur.
         </p></dd></dl></div><p>
     </p></dd><dt><span class="term"><code class="literal">ALL</code></span></dt><dd><p>
      Affiche les valeurs de tous les paramètres de configuration avec leur description.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.179.7" }

<div class="pgContent"><p>
   La fonction <code class="function">current_setting</code> affiche les mêmes
   informations. Voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SET" title="9.27.1. Fonctions de configuration">Section 9.27.1</a>. De plus, la vue
   système
   <a class="link" href="view-pg-settings.html" title="54.24. pg_settings"><code class="structname">pg_settings</code></a>
   propose la même information.
  </p></div>

## Exemples { id="id-1.9.3.179.8" }

<div class="pgContent"><p>
   Affiche la configuration courante du paramètre
   <code class="varname">datestyle</code> :

   </p><pre class="programlisting">SHOW datestyle;
 datestyle
-----------
 ISO, MDY
(1 row)
   </pre><p>
  </p><p>
   Affiche la configuration courante du paramètre <code class="varname">geqo</code> :
   </p><pre class="programlisting">SHOW geqo;
 geqo
------
 on
(1 row)
   </pre><p>
  </p><p>
   Affiche tous les paramètres :
   </p><pre class="programlisting">            name         | setting |                description
-------------------------+---------+-------------------------------------------------
 allow_system_table_mods | off     | Allows modifications of the structure of ...
    .
    .
    .
 xmloption               | content | Sets whether XML data in implicit parsing ...
 zero_damaged_pages      | off     | Continues processing past damaged page headers.
(196 rows)
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.179.9" }

<div class="pgContent"><p>
   La commande <code class="command">SHOW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.179.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>, <a class="xref" href="sql-reset.html" title="RESET"><span class="refentrytitle">RESET</span></a></span></div>
