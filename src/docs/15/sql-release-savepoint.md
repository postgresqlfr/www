---
title: "RELEASE SAVEPOINT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">RELEASE SAVEPOINT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-release-savepoint.html">18</a> / <a href="../17/sql-release-savepoint.html">17</a> / <a href="../16/sql-release-savepoint.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-reindex.html" title="REINDEX">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-reset.html" title="RESET">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">REINDEX </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> RESET</td></tr></table></div><a id="SQL-RELEASE-SAVEPOINT"></a><div class="titlepage"></div><a id="id-1.9.3.164.1" class="indexterm"></a><a id="id-1.9.3.164.2" class="indexterm"></a></div>

## <span class="refentrytitle">RELEASE SAVEPOINT</span>

<div class="pgContent"><p>RELEASE SAVEPOINT — détruit un point de sauvegarde précédemment défini</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">RELEASE [ SAVEPOINT ] <em class="replaceable"><code>nom_pointsauvegarde</code></em>
  </pre></div>

## Description { id="id-1.9.3.164.6" }

<div class="pgContent"><p>
   <code class="command">RELEASE SAVEPOINT</code> détruit un point de sauvegarde
   défini précédemment dans la transaction courante.
  </p><p>
   La destruction d'un point de sauvegarde le rend indisponible comme point de retour.
   C'est, pour l'utilisateur, le seul comportement visible. Elle ne
   défait pas les commandes exécutées après l'établissement du point de
   sauvegarde (pour cela, voir <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a>). Détruire un point de sauvegarde quand il
   n'est plus nécessaire peut permettre au système de récupérer certaines
   ressources sans attendre la fin de la transaction.
  </p><p>
   <code class="command">RELEASE SAVEPOINT</code> détruit aussi tous les points de
   sauvegarde créés ultérieurement au point de sauvegarde indiqué.
  </p></div>

## Paramètres { id="id-1.9.3.164.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_pointsauvegarde</code></em></span></dt><dd><p>
      Le nom du point de sauvegarde à détruire.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.164.8" }

<div class="pgContent"><p>
   Spécifier un nom de point de sauvegarde qui n'a pas été défini est une erreur.
  </p><p>
   Il n'est pas possible de libérer un point de sauvegarde lorsque la transaction
   est dans un état d'annulation.
  </p><p>
   Si plusieurs points de transaction ont le même nom, seul le plus récemment
   défini et non libéré est libéré. Des commandes répétées libéreront
   progressivement les anciens points de transaction.
  </p></div>

## Exemples { id="id-1.9.3.164.9" }

<div class="pgContent"><p>
   Pour établir puis détruire un point de sauvegarde :
   </p><pre class="programlisting">BEGIN;
    INSERT INTO table1 VALUES (3);
    SAVEPOINT mon_pointsauvegarde;
    INSERT INTO table1 VALUES (4);
    RELEASE SAVEPOINT mon_pointsauvegarde;
COMMIT;
   </pre><p>
   La transaction ci-dessus insère à la fois 3 et 4.
  </p></div>

## Compatibilité { id="id-1.9.3.164.10" }

<div class="pgContent"><p>
   Cette commande est conforme au standard <acronym class="acronym">SQL</acronym>. Le standard
   impose le mot clé <code class="literal">SAVEPOINT</code> mais
   <span class="productname">PostgreSQL</span> autorise son omission.
  </p></div>

## Voir aussi { id="id-1.9.3.164.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a></span></div>
