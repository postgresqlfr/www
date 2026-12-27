---
title: "38.5. Un exemple de trigger sur événement de table modifiée"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Un exemple de trigger sur événement de table modifiée</span><div class="supported-versions">Supported Versions: <a href="../18/event-trigger-table-rewrite-example.html">18</a> / <strong>17</strong> / <a href="../16/event-trigger-table-rewrite-example.html">16</a> / <a href="../15/event-trigger-table-rewrite-example.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="event-trigger-example.html" title="38.4. Un exemple complet de trigger sur événement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-trigger-database-login-example.html" title="38.6. Exemple de trigger sur événement de connexion">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.4. Un exemple complet de trigger sur événement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.6. Exemple de trigger sur événement de connexion</td></tr></table></div></div>

## 38\.5\. Un exemple de trigger sur événement de table modifiée { id="EVENT-TRIGGER-TABLE-REWRITE-EXAMPLE" }

<div class="pgContent"><p>
   Grâce à l'événement <code class="literal">table_rewrite</code>, il est
   possible d'écrire une fonction qui autorise les modifications d'une
   table seulement pendant les heures de maintenance.
  </p><p>
   Ci-dessous un exemple d'implémentation d'une telle règle.
   </p><pre class="programlisting">
CREATE OR REPLACE FUNCTION pas_de_modification()
 RETURNS event_trigger
 LANGUAGE plpgsql AS
$$
---
--- Implémentation d'une règle de modification de table:
---  pas de modifications de public.foo, les
---  autres tables peuvent l'être entre 01:00 et 06:00 du matin
---  sauf si elles ont plus de 100 blocs
---
DECLARE
  table_oid oid := pg_event_trigger_table_rewrite_oid();
  heure_courante integer := extract('hour' from current_time);
  pages integer;
  max_pages integer := 100;
BEGIN
  IF pg_event_trigger_table_rewrite_oid() = 'public.foo'::regclass
  THEN
        RAISE EXCEPTION 'Vous n''êtes pas autorisé à modifier la table %',
                        table_oid::regclass;
  END IF;

  SELECT INTO pages relpages FROM pg_class WHERE oid = table_oid;
  IF pages &gt; max_pages
  THEN
        RAISE EXCEPTION 'les modifications ne sont seulement permises que pour les tables ayant un nombre de blocs inférieur à %',
                        max_pages;
  END IF;

  IF heure_courante NOT BETWEEN 1 AND 6
  THEN
        RAISE EXCEPTION 'les modifications sont seulement autorisées entre 01:00 et 06:00 du matin';
  END IF;
END;
$$;

CREATE EVENT TRIGGER pas_de_modifications_permises
                  ON table_rewrite
   EXECUTE FUNCTION pas_de_modification();
   </pre><p>
  </p></div>
