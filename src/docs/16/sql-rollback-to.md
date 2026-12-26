<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ROLLBACK TO SAVEPOINT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED" /><link rel="next" href="sql-savepoint.html" title="SAVEPOINT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ROLLBACK TO SAVEPOINT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-savepoint.html" title="SAVEPOINT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ROLLBACK PREPARED </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SAVEPOINT</td></tr></table></div><div class="refentry" id="SQL-ROLLBACK-TO"><div class="titlepage"></div><a id="id-1.9.3.169.1" class="indexterm"></a><a id="id-1.9.3.169.2" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></h2><p>ROLLBACK TO SAVEPOINT — annule les instructions jusqu'au point de sauvegarde</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ROLLBACK [ WORK | TRANSACTION ] TO [ SAVEPOINT ] <em class="replaceable"><code>nom_pointsauvegarde</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.169.6"><h2>Description</h2><p>
   Annule toutes les commandes qui ont été exécutées après l'établissement du
   point de sauvegarde, puis démarre une nouvelle sous-transactiona au même
   niveau de transaction. Le point de sauvegarde reste valide. Il est possible d'y
   d'y revenir encore si cela s'avérait nécessaire.
  </p><p>
   <code class="command">ROLLBACK TO SAVEPOINT</code> détruit implicitement tous les points de
   sauvegarde établis après le point de sauvegarde indiqué.
  </p></div><div class="refsect1" id="id-1.9.3.169.7"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_pointsauvegarde</code></em></span></dt><dd><p>
      Le point de sauvegarde où retourner.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.169.8"><h2>Notes</h2><p>
   <a class="link" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT"><code class="command">RELEASE SAVEPOINT</code></a>
   est utilisé pour détruire un point de sauvegarde
   sans annuler les effets de commandes exécutées après son établissement.
  </p><p>
   Spécifier un nom de point de sauvegarde inexistant est une erreur.
  </p><p>
   Les curseurs ont un comportement quelque peu non transactionnel en ce qui
   concerne les points de sauvegarde. Tout curseur ouvert à l'intérieur d'un
   point de sauvegarde est fermé lorsque le point de sauvegarde est rejoint.
   Si un curseur précédemment ouvert est affecté par une commande
   <code class="command">FETCH</code> ou <code class="command">MOVE</code> à l'intérieur d'un
   point de sauvegarde rejoint par la suite, la position du curseur reste
   celle obtenue par <code class="command">FETCH</code> (c'est-à-dire que le déplacement
   du curseur dû au <code class="command">FETCH</code> n'est pas annulé). La fermeture
   d'un curseur n'est pas non plus remise en cause par une annulation.
   Néanmoins, certains effets de bord causés par la requête du curseur (comme
   les effets de bord des fonctions volatiles appelées par la requête)
   <span class="emphasis"><em>sont</em></span> annulés s'ils surviennent lors d'un point de
   sauvegarde qui est annulé plus tard. Un curseur dont l'exécution provoque
   l'annulation d'une transaction est placé dans un état non exécutable. De ce
   fait, alors même que la transaction peut être restaurée par
   <code class="command">ROLLBACK TO SAVEPOINT</code>, le curseur ne peut plus être
   utilisé.
  </p></div><div class="refsect1" id="id-1.9.3.169.9"><h2>Exemples</h2><p>
   Pour annuler les effets des commandes exécutées après l'établissement de
   <code class="literal">mon_pointsauvegarde</code> :
   </p><pre class="programlisting">ROLLBACK TO SAVEPOINT mon_pointsauvegarde;
   </pre><p>
  </p><p>
   La position d'un curseur n'est pas affectée par l'annulation des points
   de sauvegarde :
   </p><pre class="programlisting">BEGIN;

DECLARE foo CURSOR FOR SELECT 1 UNION SELECT 2;

SAVEPOINT foo;

FETCH 1 FROM foo;
 ?column?
----------
        1

ROLLBACK TO SAVEPOINT foo;

FETCH 1 FROM foo;
 ?column?
----------
        2

COMMIT;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.169.10"><h2>Compatibilité</h2><p>
   Le standard <acronym class="acronym">SQL</acronym> spécifie que le mot clé
   <code class="literal">SAVEPOINT</code> est obligatoire mais <span class="productname">PostgreSQL</span>
   et <span class="productname">Oracle</span> autorisent son omission.
   SQL n'autorise que <code class="literal">WORK</code>, pas <code class="literal">TRANSACTION</code>, après
   <code class="literal">ROLLBACK</code>. De plus, SQL dispose d'une clause optionnelle
   <code class="literal">AND [ NO ] CHAIN</code> qui n'est actuellement pas supportée par
   <span class="productname">PostgreSQL</span>. Pour le reste, cette commande est conforme au standard
   SQL.
  </p></div><div class="refsect1" id="id-1.9.3.169.11"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT"><span class="refentrytitle">RELEASE SAVEPOINT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a></span></div></div></div></body></html>