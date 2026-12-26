<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>45.7. Triggers sur événements avec PL/Perl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plperl-triggers.html" title="45.6. Triggers PL/Perl" /><link rel="next" href="plperl-under-the-hood.html" title="45.8. PL/Perl sous le capot" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Triggers sur événements avec PL/Perl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plperl-triggers.html" title="45.6. Triggers PL/Perl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl-under-the-hood.html" title="45.8. PL/Perl sous le capot">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">45.6. Triggers PL/Perl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.8. PL/Perl sous le capot</td></tr></table></div><div class="sect1" id="PLPERL-EVENT-TRIGGERS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">45.7. Triggers sur événements avec PL/Perl <a href="#PLPERL-EVENT-TRIGGERS" class="id_link">#</a></h2></div></div></div><p>
   PL/Perl peut être utilisé pour écrire des fonctions trigger sur événement.
   Dans ce type de fonctions, la référence hachée <code class="varname">$_TD</code>
   contient des informations sur l'événement du trigger.
   <code class="varname">$_TD</code> est une variable globale, qui obtient une valeur
   locale séparée à chaque invocation du trigger. Les champs disponibles
   via <code class="varname">$_TD</code> sont :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">$_TD-&gt;{event}</code></span></dt><dd><p>
       Le nom de l'événement pour lequel le trigger a été déclenché.
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{tag}</code></span></dt><dd><p>
       La balise de la commande pour laquelle le trigger a été déclenché.
      </p></dd></dl></div><p>
  </p><p>
   Le code de retour de la fonction trigger est ignoré.
  </p><p>
   Voici un exemple de fonction trigger sur événement, illustrant certaines
   des informations ci-dessus :
</p><pre class="programlisting">
CREATE OR REPLACE FUNCTION perlsnitch() RETURNS event_trigger AS $$
  elog(NOTICE, "perlsnitch: " . $_TD-&gt;{event} . " " . $_TD-&gt;{tag} . " ");
$$ LANGUAGE plperl;

CREATE EVENT TRIGGER perl_a_snitch
    ON ddl_command_start
    EXECUTE FUNCTION perlsnitch();
   </pre><p>
  </p></div></div></body></html>