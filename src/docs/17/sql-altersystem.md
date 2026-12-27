---
title: "ALTER SYSTEM"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER SYSTEM</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altersystem.html">18</a> / <strong>17</strong> / <a href="../16/sql-altersystem.html">16</a> / <a href="../15/sql-altersystem.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altertable.html" title="ALTER TABLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER SUBSCRIPTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER TABLE</td></tr></table></div><a id="SQL-ALTERSYSTEM"></a><div class="titlepage"></div><a id="id-1.9.3.34.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER SYSTEM</span>

<div class="pgContent"><p>ALTER SYSTEM — Modifier un paramètre de configuration du serveur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER SYSTEM SET <em class="replaceable"><code>paramètre_configuration</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> [, ...] | DEFAULT }

ALTER SYSTEM RESET <em class="replaceable"><code>paramètre_configuration</code></em>
ALTER SYSTEM RESET ALL
  </pre></div>

## Description { id="id-1.9.3.34.5" }

<div class="pgContent"><p>
   <code class="command">ALTER SYSTEM</code> est utilisé pour modifier les paramètres de
   configuration du serveur pour l'instance complète. Cette méthode peut être
   plus pratique que la méthode traditionnelle revenant à éditer manuellement le
   fichier <code class="filename">postgresql.conf</code>. <code class="command">ALTER
   SYSTEM</code> écrit la valeur du paramètre indiqué dans le fichier
   <code class="filename">postgresql.auto.conf</code>, qui est lu en plus du fichier
   <code class="filename">postgresql.conf</code>. Configurer un paramètre à
   <code class="literal">DEFAULT</code>, ou utiliser la variante <code class="command">RESET</code>,
   supprime le paramètre du fichier <code class="filename">postgresql.auto.conf</code>.
   Utilisez <code class="literal">RESET ALL</code> pour supprimer tous les paramètres
   configurés dans ce fichier.
  </p><p>
   Les nouvelles valeurs des paramètres configurés avec <code class="command">ALTER
   SYSTEM</code> seront prises en compte après le prochain rechargement de la
   configuration ou le prochain redémarrage du serveur dans le cas des
   paramètres nécessitant un redémarrage. Un rechargement de la configuration du
   serveur peut se faire en appelant la fonction SQL
   <code class="function">pg_reload_conf()</code>, en exécutant la commande
   <code class="literal">pg_ctl reload</code> ou en envoyant un signal
   <span class="systemitem">SIGHUP</span> au processus principal du serveur.
  </p><p>
   Seuls les superutilisateurs et les utilisateurs disposant du droit
   <code class="literal">ALTER SYSTEM</code> sur un paramètre peuvent le modifier en
   utilisant <code class="command">ALTER SYSTEM</code>. De plus, comme cette commande
   agit directement sur le système de fichiers et ne peut pas être annulée, elle
   n'est pas autorisée dans un bloc de transaction et dans une fonction.
  </p></div>

## Paramètres { id="id-1.9.3.34.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>paramètre_configuration</code></em></span></dt><dd><p>
      Nom d'un paramètre configurable. Les paramètres disponibles sont
      documentés dans <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      Nouvelle valeur du paramètre. Les valeurs peuvent être spécifiées en tant
      que constantes de chaîne, identifiants, nombres ou listes de valeurs
      séparées par des virgules, suivant le paramètre.
      Les valeurs qui ne sont ni des nombres ni des identifiants valides
      doivent être placées entre guillemets.
      <code class="literal">DEFAULT</code> peut être utilisé pour supprimer le paramètre
      et sa valeur du fichier <code class="filename">postgresql.auto.conf</code>.
     </p><p>
      Pour certains des paramètres acceptant des listes, des valeurs entre
      guillemets peuvent produire une sortie avec des guillemets doubles
      pour conserver espaces blancs et virgules ; pour les autres,
      les guillemets doubles doivent être utilisés à l'intérieur de
      chaînes comprises entre des guillemets simples pour obtenir cet
      effet.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.34.7" }

<div class="pgContent"><p>
   Cette commande ne peut pas être utilisée pour configurer le paramètre <a class="xref" href="runtime-config-file-locations.html#GUC-DATA-DIRECTORY">data_directory</a>, <a class="xref" href="runtime-config-compatible.html#GUC-ALLOW-ALTER-SYSTEM">allow_alter_system</a>,
   ainsi que les paramètres qui ne sont pas
   autorisés dans le fichier <code class="filename">postgresql.conf</code> (donc les
   <a class="link" href="runtime-config-preset.html" title="19.15. Options préconfigurées">options préconfigurées</a>).
  </p><p>
   Voir <a class="xref" href="config-setting.html" title="19.1. Paramètres de configuration">Section 19.1</a> pour d'autres façons de configurer les
   paramètres.
  </p><p>
   <code class="literal">ALTER SYSTEM</code> peut être désactivé en configurant
   <a class="xref" href="runtime-config-compatible.html#GUC-ALLOW-ALTER-SYSTEM">allow_alter_system</a> à <code class="literal">off</code>, mais
   ceci n'est pas un mécanisme de sécurité (comme expliqué en détail dans
   la documentation de ce paramètre).
  </p></div>

## Exemples { id="id-1.9.3.34.8" }

<div class="pgContent"><p>
   Configurer le paramètre <code class="literal">wal_level</code> :
   </p><pre class="programlisting">
ALTER SYSTEM SET wal_level = replica;
   </pre><p>
  </p><p>
   Annuler cette configuration et restaurer le paramétrage indiqué dans le
   fichier <code class="filename">postgresql.conf</code> :
   </p><pre class="programlisting">
ALTER SYSTEM RESET wal_level;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.34.9" }

<div class="pgContent"><p>
   La commande <code class="command">ALTER SYSTEM</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.34.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>, <a class="xref" href="sql-show.html" title="SHOW"><span class="refentrytitle">SHOW</span></a></span></div>
