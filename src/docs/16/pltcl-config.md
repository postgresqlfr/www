<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.11. Configuration PL/Tcl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl-transactions.html" title="44.10. Gestion des transactions" /><link rel="next" href="pltcl-procnames.html" title="44.12. Noms de procédure Tcl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Configuration PL/Tcl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-transactions.html" title="44.10. Gestion des transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-procnames.html" title="44.12. Noms de procédure Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.10. Gestion des transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.12. Noms de procédure Tcl</td></tr></table></div><div class="sect1" id="PLTCL-CONFIG"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.11. Configuration PL/Tcl <a href="#PLTCL-CONFIG" class="id_link">#</a></h2></div></div></div><p>
   Cette section liste les paramètre de configuration qui affectent
   <span class="application">PL/Tcl</span>.
  </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-PLTCL-START-PROC"><span class="term">
     <code class="varname">pltcl.start_proc</code> (<code class="type">string</code>)
     <a id="id-1.8.9.15.3.1.1.3" class="indexterm"></a>
    </span> <a href="#GUC-PLTCL-START-PROC" class="id_link">#</a></dt><dd><p>
      Ce paramètre, s'il est positionné à autre chose qu'une chaîne vide,
      spécifie le nom (potentiellement qualifié du schéma) d'ue fonction
      PL/Tcl sans paramètre qui doit être exécutée chaque fois qu'un nouvel
      interpréteur Tcl est créé pour Pl/Tcl.  Une telle fonction peut
      effectuer une initialisation pour la session, comme charger du code Tcl
      additionnel.  Un nouvel interpréteur Tcl est créé wuen une fonction
      PL/Tcl est exécutée pour la première fois dans une session, ou quand un
      autre interpréteur doit être créé du fait de l'appel à une fonction
      PL/Tcl par un nouveau rôle SQL.
     </p><p>
      La fonction référencée doit être écrite dans le langage
      <code class="literal">pltcl</code>, et ne doit pas être marquée comme
      <code class="literal">SECURITY DEFINER</code>.  (Ces restrictions s'assurent que
      la fonction est lancée dans l'interpréteur qu'elle est censée
      initialisée.)  L'utilisateur courant doit avoir l'autorisation
      d'appeler cette fonction également.
     </p><p>
      Si la fonction échoue avec une erreur cela annulera l'appel à la
      fonction qui a causée la création du nouvel interpréteur et l'erreur
      sera propagée jusqu'à la requête appelante, annulant de fait la
      transaction ou sous transaction courante.  Toute action déjà effectuée
      au sein de Tcl ne sera pas annulée; toutefois, cette interpréteur ne
      sera jamais réutilisé.  Si le langage est utilisé à nouveau
      l'initialisation sera de nouveau tentée avec une nouvel interpréteur
      Tcl.
     </p><p>
      Seuls les superutilisateurs peuvent modifier ce paramètre.  Bien que ce
      paramètre puisse être changé au sein d'une session, un tel changement
      n'affectera pas les interpréteurs Tcl qui ont déjà été créés.
     </p></dd><dt id="GUC-PLTCLU-START-PROC"><span class="term">
     <code class="varname">pltclu.start_proc</code> (<code class="type">string</code>)
     <a id="id-1.8.9.15.3.2.1.3" class="indexterm"></a>
    </span> <a href="#GUC-PLTCLU-START-PROC" class="id_link">#</a></dt><dd><p>
      Ce paramètre est exactement comme <code class="varname">pltcl.start_proc</code>,
      sauf qu'il s'applique à PL/TclU.  La fonction référencée doit être
      écrite dans le langage <code class="literal">pltclu</code>.
     </p></dd></dl></div></div></div></body></html>