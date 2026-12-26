<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.7. Fonctions trigger sur événement en PL/Tcl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl-trigger.html" title="44.6. Fonctions triggers en PL/Tcl" /><link rel="next" href="pltcl-error-handling.html" title="44.8. Gestion des erreurs avec PL/Tcl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Fonctions trigger sur événement en PL/Tcl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-trigger.html" title="44.6. Fonctions triggers en PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-error-handling.html" title="44.8. Gestion des erreurs avec PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.6. Fonctions triggers en PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.8. Gestion des erreurs avec PL/Tcl</td></tr></table></div><div class="sect1" id="PLTCL-EVENT-TRIGGER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.7. Fonctions trigger sur événement en PL/Tcl <a href="#PLTCL-EVENT-TRIGGER" class="id_link">#</a></h2></div></div></div><a id="id-1.8.9.11.2" class="indexterm"></a><p>
   Les fonctions triggers sur événement peuvent être écrites en PL/Tcl.
   <span class="productname">PostgreSQL</span> requiert qu'une fonction qui doit
   être appelée comme trigger sur événement doit être déclarée comme une
   fonction sans arguments et comme renvoyant le type
   <code class="literal">event_trigger</code>.
  </p><p>
   L'information provenant du gestionnaire des triggers est passée au corps
   de la fonction avec les variables suivantes :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="varname">$TG_event</code></span></dt><dd><p>
       Le nom de l'événement pour lequel le trigger a été déclenché.
      </p></dd><dt><span class="term"><code class="varname">$TG_tag</code></span></dt><dd><p>
       La balise de la commande pour laquelle le trigger a été déclenché.
      </p></dd></dl></div><p>
  </p><p>
   La valeur de retour de la fonction trigger est ignorée.
  </p><p>
   Voici un petit exemple de fonction trigger sur événement qui lève un
   message <code class="literal">NOTICE</code> à chaque fois qu'une commande supportée
   est exécutée :

   </p><pre class="programlisting">
CREATE OR REPLACE FUNCTION tclsnitch() RETURNS event_trigger AS $$
  elog NOTICE "tclsnitch: $TG_event $TG_tag"
$$ LANGUAGE pltcl;

CREATE EVENT TRIGGER tcl_a_snitch ON ddl_command_start EXECUTE FUNCTION tclsnitch();
   </pre><p>
  </p></div></div></body></html>