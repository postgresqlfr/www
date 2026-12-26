<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>RELEASE SAVEPOINT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-reindex.html" title="REINDEX" /><link rel="next" href="sql-reset.html" title="RESET" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">RELEASE SAVEPOINT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-reindex.html" title="REINDEX">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-reset.html" title="RESET">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">REINDEX </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> RESET</td></tr></table></div><div class="refentry" id="SQL-RELEASE-SAVEPOINT"><div class="titlepage"></div><a id="id-1.9.3.164.1" class="indexterm"></a><a id="id-1.9.3.164.2" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">RELEASE SAVEPOINT</span></h2><p>RELEASE SAVEPOINT — relâche un point de sauvegarde précédemment défini</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">RELEASE [ SAVEPOINT ] <em class="replaceable"><code>nom_pointsauvegarde</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.164.6"><h2>Description</h2><p>
   <code class="command">RELEASE SAVEPOINT</code> relâche le point de sauvegarde nommé
   et tous les points de sauvegardes actifs créés après le point de sauvegarde
   nommé. Il libère leurs ressources. Tous les changements réalisés après la
   création du point de sauvegarde qui n'étaient pas déjà annulés sont fusionnés
   dans la transaction ou le point de sauvegarde qui était actif quand le
   point de sauvegarde nommé a été créé. Les changements réalisés après
   <code class="command">RELEASE SAVEPOINT</code> feront aussi partie de cette transaction
   ou point de sauvegarde actif..
  </p><p>
   <code class="command">RELEASE SAVEPOINT</code> détruit aussi tous les points de
   sauvegarde créés ultérieurement au point de sauvegarde indiqué.
  </p></div><div class="refsect1" id="id-1.9.3.164.7"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_pointsauvegarde</code></em></span></dt><dd><p>
      Le nom du point de sauvegarde à relâcher.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.164.8"><h2>Notes</h2><p>
   Spécifier un nom de point de sauvegarde qui n'a pas été défini est une erreur.
  </p><p>
   Il n'est pas possible de relâcher un point de sauvegarde lorsque la transaction
   est dans un état d'annulation ; pour ce faire, utilisez <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a>.
  </p><p>
   Si plusieurs points de transaction ont le même nom, seul le plus récemment
   défini et non libéré est libéré. Des commandes répétées libéreront
   progressivement les anciens points de transaction.
  </p></div><div class="refsect1" id="id-1.9.3.164.9"><h2>Exemples</h2><p>
   Pour établir puis relâcher un point de sauvegarde :
   </p><pre class="programlisting">BEGIN;
    INSERT INTO table1 VALUES (3);
    SAVEPOINT mon_pointsauvegarde;
    INSERT INTO table1 VALUES (4);
    RELEASE SAVEPOINT mon_pointsauvegarde;
COMMIT;
   </pre><p>
   La transaction ci-dessus insère à la fois 3 et 4.
  </p><p>
   Un exemple plus complexe avec plusieurs sous-transactions imbriquées :
</p><pre class="programlisting">
BEGIN;
    INSERT INTO table1 VALUES (1);
    SAVEPOINT sp1;
    INSERT INTO table1 VALUES (2);
    SAVEPOINT sp2;
    INSERT INTO table1 VALUES (3);
    RELEASE SAVEPOINT sp2;
    INSERT INTO table1 VALUES (4))); -- génère une erreur
</pre><p>
   Dans cet exemple, l'application demande de relâcher le point de sauvegarde
   <code class="literal">sp2</code>, qui a inséré 3. Ceci modifie le contexte de la
   transaction de l'insertion en <code class="literal">sp1</code>. Quand l'instruction
   qui essaie d'insérer la valeur 4 génère une erreur, l'insertion de 2 et 4
   est perdue parce qu'elles sont dans le même point de sauvegarde maintenant
   annulé, et la valeur 3 est dans le même contexte de transaction.
   L'application peut maintenant uniquement choisir une de ces deux commandes,
   car toutes les autres seront ignorées :
</p><pre class="programlisting">
   ROLLBACK;
   ROLLBACK TO SAVEPOINT sp1;
</pre><p>
   Choisir <code class="command">ROLLBACK</code> annulera tout, ceci incluant la valeur
   1 alors que <code class="command">ROLLBACK TO SAVEPOINT sp1</code> retiendra la valeur
   1 et permettra à la transaction de continuer.
  </p></div><div class="refsect1" id="id-1.9.3.164.10"><h2>Compatibilité</h2><p>
   Cette commande est conforme au standard <acronym class="acronym">SQL</acronym>. Le standard
   impose le mot clé <code class="literal">SAVEPOINT</code> mais
   <span class="productname">PostgreSQL</span> autorise son omission.
  </p></div><div class="refsect1" id="id-1.9.3.164.11"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a></span></div></div></div></body></html>