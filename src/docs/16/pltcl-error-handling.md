<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.8. Gestion des erreurs avec PL/Tcl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl-event-trigger.html" title="44.7. Fonctions trigger sur événement en PL/Tcl" /><link rel="next" href="pltcl-subtransactions.html" title="44.9. Sous-transactions explicites dans PL/Tcl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Gestion des erreurs avec PL/Tcl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-event-trigger.html" title="44.7. Fonctions trigger sur événement en PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-subtransactions.html" title="44.9. Sous-transactions explicites dans PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.7. Fonctions trigger sur événement en PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.9. Sous-transactions explicites dans PL/Tcl</td></tr></table></div><div class="sect1" id="PLTCL-ERROR-HANDLING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.8. Gestion des erreurs avec PL/Tcl <a href="#PLTCL-ERROR-HANDLING" class="id_link">#</a></h2></div></div></div><a id="id-1.8.9.12.2" class="indexterm"></a><p>
   Le code Tcl contenu ou appelé à partir d'une fonction PL/Tcl peut lever
   une erreur, soit en exécutant des opérations invalides ou en générant
   une erreur en utilisant la commande Tcl <code class="function">error</code> ou la
   commande PL/Tcl <code class="function">elog</code>. Si une erreur n'est pas
   rattrapée mais est autorisée à être propagée en dehors du niveau racine de
   l'exécution de la fonction PL/Tcl, elle est rapportée comme une erreur SQL
   dans la requête appelant la fonction.
  </p><p>
   Les erreurs SQL survenant dans les commandes PL/Tcl
   <code class="function">spi_exec</code>, <code class="function">spi_prepare</code>
   et <code class="function">spi_execp</code> sont rapportées comme des erreurs Tcl,
   donc elles sont récupérables par la commande Tcl <code class="function">catch</code>.
   (Chacune des ces commandes PL/Tcl exécutent leurs opérations SQL dans une
   sous transaction, qui est annulée en cas d'erreur, si bien que n'importe
   quelle opération partiellement terminée sera automatiquement nettoyée.)
   De la même façon, si une erreur se propage en dehors du niveau racine sans
   avoir été rattrapée, elle sera rapportée en erreur SQL.
  </p><p>
   Tcl fournit une variable <code class="varname">errorCode</code> pouvant représenter
   des informations supplémentaires sur une erreur dans un format qui est
   simple à interpréter pour les programmes Tcl. Le contenu est dans le format
   liste Tcl, et le premier mot identifie le sous-système ou la bibliothèque
   rapportant l'erreur ; au-delà, le contenu est laissé au sous-système
   individuel ou à la bibliothèque. Pour les erreurs au niveau base rapportées
   par les commandes PL/Tcl commands, le premier mot est
   <code class="literal">POSTGRES</code>, le second est le numéro de version du serveur,
   et les mots supplémentaires sont les paires nom/valeur des champs fournissant
   des informations détaillées sur l'erreur.
   Les champs <code class="varname">SQLSTATE</code>, <code class="varname">condition</code>
   et <code class="varname">message</code> sont toujours fournies (les deux premiers
   représentent le code d'erreur et le nom de la condition comme indiqués dans
   <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>). Les champs potentiellement présents
   incluent
   <code class="varname">detail</code>, <code class="varname">hint</code>, <code class="varname">context</code>,
   <code class="varname">schema</code>, <code class="varname">table</code>, <code class="varname">column</code>,
   <code class="varname">datatype</code>, <code class="varname">constraint</code>,
   <code class="varname">statement</code>, <code class="varname">cursor_position</code>,
   <code class="varname">filename</code>, <code class="varname">lineno</code> et
   <code class="varname">funcname</code>.
  </p><p>
   Une façon agréable de travailler avec l'information
   <code class="varname">errorCode</code> de PL/Tcl est de la charger dans un tableau
   pour que les noms du champ deviennent des indices du tableau. Un code
   relatif ressemblerait à ceci :
   </p><pre class="programlisting">
if {[catch { spi_exec $sql_command }]} {
    if {[lindex $::errorCode 0] == "POSTGRES"} {
        array set errorArray $::errorCode
        if {$errorArray(condition) == "undefined_table"} {
            # gestion de la table manquante
        } else {
            # gestion des autres types d'erreur SQL
        }
    }
}
   </pre><p>
   (Les symboles deux-points spécifient explicitement que
   <code class="varname">errorCode</code> est une variable globale.)
  </p></div></div></body></html>