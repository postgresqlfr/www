<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CHECKPOINT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-call.html" title="CALL" /><link rel="next" href="sql-close.html" title="CLOSE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CHECKPOINT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-call.html" title="CALL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-close.html" title="CLOSE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CALL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CLOSE</td></tr></table></div><div class="refentry" id="SQL-CHECKPOINT"><div class="titlepage"></div><a id="id-1.9.3.49.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CHECKPOINT</span></h2><p>CHECKPOINT — Forcer un checkpoint dans le journal des transactions</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CHECKPOINT
  </pre></div><div class="refsect1" id="id-1.9.3.49.5"><h2>Description</h2><p>
   Un checkpoint est un point dans la séquence du journal des transactions pour
   lequel tous les fichiers de données ont été mis à jour pour refléter
   l'information des journaux. Tous les fichiers de données sont écrits sur le
   disque. Il convient de se référer à <a class="xref" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction">Chapitre 30</a> pour plus
   d'informations sur ce qui se produit lors d'un checkpoint.
  </p><p>
   La commande <code class="command">CHECKPOINT</code> force un checkpoint immédiat, sans
   attendre le checkpoint régulier planifié par le système et contrôlé par les
   paramètres de <a class="xref" href="runtime-config-wal.html#RUNTIME-CONFIG-WAL-CHECKPOINTS" title="20.5.2. Points de vérification">Section 20.5.2</a>.
   <code class="command">CHECKPOINT</code> n'est généralement pas utilisé en temps normal.
  </p><p>
   S'il est exécuté lors d'une restauration, la commande
   <code class="command">CHECKPOINT</code> forcera un restartpoint (voir <a class="xref" href="wal-configuration.html" title="30.5. Configuration des journaux de transaction">Section 30.5</a>) plutôt que l'écriture d'un nouveau checkpoint.
  </p><p>
   Seuls les superutilisateurs et les utilisateurs disposant des droits du rôle
   <a class="link" href="predefined-roles.html#PREDEFINED-ROLES-TABLE" title="Tableau 22.1. Rôles prédéfinis"><code class="literal">pg_checkpoint</code></a>
   peuvent exécuter <code class="command">CHECKPOINT</code>.
  </p></div><div class="refsect1" id="id-1.9.3.49.6"><h2>Compatibilité</h2><p>
   La commande <code class="command">CHECKPOINT</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div></div></div></body></html>