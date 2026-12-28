---
title: "ALTER SYSTEM"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER SYSTEM</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altersystem.html">18</a> / <strong>17</strong> / <a href="../16/sql-altersystem.html">16</a> / <a href="../15/sql-altersystem.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER SUBSCRIPTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-altersystem.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertable.html" title="ALTER TABLE">ALTER TABLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERSYSTEM"></a><div class="titlepage"></div><a id="id-1.9.3.34.1" class="indexterm"></a></div>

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
   </p></div>

```sql
ALTER SYSTEM SET wal_level = replica;
   
```

<div class="pgContent"><p>
  </p><p>
   Annuler cette configuration et restaurer le paramétrage indiqué dans le
   fichier <code class="filename">postgresql.conf</code> :
   </p></div>

```sql
ALTER SYSTEM RESET wal_level;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.34.9" }

<div class="pgContent"><p>
   La commande <code class="command">ALTER SYSTEM</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.34.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>, <a class="xref" href="sql-show.html" title="SHOW"><span class="refentrytitle">SHOW</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER SUBSCRIPTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-altersystem.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertable.html" title="ALTER TABLE">ALTER TABLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-altersystem.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_system.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
