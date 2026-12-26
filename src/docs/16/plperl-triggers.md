<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>45.6. Triggers PL/Perl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plperl-trusted.html" title="45.5. Niveaux de confiance de PL/Perl" /><link rel="next" href="plperl-event-triggers.html" title="45.7. Triggers sur événements avec PL/Perl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Triggers PL/Perl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plperl-trusted.html" title="45.5. Niveaux de confiance de PL/Perl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl-event-triggers.html" title="45.7. Triggers sur événements avec PL/Perl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">45.5. Niveaux de confiance de PL/Perl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.7. Triggers sur événements avec PL/Perl</td></tr></table></div><div class="sect1" id="PLPERL-TRIGGERS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">45.6. Triggers PL/Perl <a href="#PLPERL-TRIGGERS" class="id_link">#</a></h2></div></div></div><p>
   PL/Perl peut être utilisé pour écrire des fonctions pour triggers.
   Dans une fonction trigger, la référence hachée
   <code class="varname">$_TD</code> contient des informations sur l'événement du
   trigger en cours. <code class="varname">$_TD</code> est une variable globale
   qui obtient une valeur locale séparée à chaque appel du trigger.
   Les champs de la référence de hachage
   <code class="varname">$_TD</code> sont :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">$_TD-&gt;{new}{foo}</code></span></dt><dd><p>
       Valeur <code class="literal">NEW</code> de la colonne <code class="literal">foo</code>
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{old}{foo}</code></span></dt><dd><p>
       Valeur <code class="literal">OLD</code> de la colonne <code class="literal">foo</code>
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{name}</code></span></dt><dd><p>
       Nom du trigger appelé
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{event}</code></span></dt><dd><p>
       Événement du trigger : <code class="literal">INSERT</code>,
       <code class="literal">UPDATE</code>, <code class="literal">DELETE</code>,
       <code class="literal">TRUNCATE</code>, <code class="literal">INSTEAD OF</code> ou
       <code class="literal">UNKNOWN</code>
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{when}</code></span></dt><dd><p>
       Quand le trigger a été appelé :
       <code class="literal">BEFORE</code> (avant), <code class="literal">AFTER</code>
       (après) ou <code class="literal">UNKNOWN</code> (inconnu)
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{level}</code></span></dt><dd><p>
       Le niveau du trigger : <code class="literal">ROW</code> (ligne),
       <code class="literal">STATEMENT</code> (instruction) ou
       <code class="literal">UNKNOWN</code> (inconnu)
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{relid}</code></span></dt><dd><p>
       L'OID de la table sur lequel le trigger a été exécuté
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{table_name}</code></span></dt><dd><p>
       Nom de la table sur lequel le trigger a été exécuté
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{relname}</code></span></dt><dd><p>
       Nom de la table sur lequel le trigger a été exécuté. Elle est obsolète
       et pourrait être supprimée dans une prochaine version. Utilisez
       $_TD-&gt;{table_name} à la place.
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{table_schema}</code></span></dt><dd><p>
       Nom du schéma sur lequel le trigger a été exécuté.
      </p></dd><dt><span class="term"><code class="literal">$_TD-&gt;{argc}</code></span></dt><dd><p>
       Nombre d'arguments de la fonction trigger
      </p></dd><dt><span class="term"><code class="literal">@{$_TD-&gt;{args}}</code></span></dt><dd><p>
       Arguments de la fonction trigger. N'existe pas si
       <code class="literal">$_TD-&gt;{argc}</code> vaut 0.
      </p></dd></dl></div><p>
  </p><p>
   Les triggers niveau ligne peuvent renvoyer un des éléments suivants :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">return;</code></span></dt><dd><p>
       Exécute l'opération
      </p></dd><dt><span class="term"><code class="literal">"SKIP"</code></span></dt><dd><p>
       N'exécute pas l'opération
      </p></dd><dt><span class="term"><code class="literal">"MODIFY"</code></span></dt><dd><p>
       Indique que la ligne <code class="literal">NEW</code> a été modifiée par la
       fonction trigger
      </p></dd></dl></div><p>
  </p><p>
   Voici un exemple d'une fonction trigger illustrant certains points
   ci-dessus :
   </p><pre class="programlisting">CREATE TABLE test (
    i int,
    v varchar
);

CREATE OR REPLACE FUNCTION valid_id() RETURNS trigger AS $$
    if (($_TD-&gt;{new}{i} &gt;= 100) || ($_TD-&gt;{new}{i} &lt;= 0)) {
        return "SKIP";    # passe la commande INSERT/UPDATE
    } elsif ($_TD-&gt;{new}{v} ne "immortal") {
        $_TD-&gt;{new}{v} .= "(modified by trigger)";
        return "MODIFY";  # modifie la ligne et exécute la commande INSERT/UPDATE
    } else {
        return;           # exécute la commande INSERT/UPDATE
    }
$$ LANGUAGE plperl;

CREATE TRIGGER test_valid_id_trig
    BEFORE INSERT OR UPDATE ON test
    FOR EACH ROW EXECUTE FUNCTION valid_id();</pre><p>
   </p></div></div></body></html>