---
title: "41.8. Gestion des transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Gestion des transactions</span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-transactions.html">18</a> / <strong>17</strong> / <a href="../16/plpgsql-transactions.html">16</a> / <a href="../15/plpgsql-transactions.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpgsql-cursors.html" title="41.7. Curseurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpgsql-errors-and-messages.html" title="41.9. Erreurs et messages">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">41.7. Curseurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 41.9. Erreurs et messages</td></tr></table></div></div>

## 41\.8\. Gestion des transactions { id="PLPGSQL-TRANSACTIONS" }

<div class="pgContent"><a id="id-1.8.8.10.2" class="indexterm"></a><p id="PLPGSQL-TRANSACTION-CHAIN">
   Une nouvelle transaction démarre avec les caractéristiques de transaction
   avec leurs valeurs par défaut, comme le niveau d'isolation.
   Dans le cas où les transactions sont validées à l'intérieur d'une
   boucle, on peut désirer qu'une transaction démarre automatiquement
   avec les mêmes caractéristiques que la précédente. Les commandes
   <code class="command">COMMIT AND CHAIN</code> et <code class="command">ROLLBACK AND
    CHAIN</code> font cela.
  </p><p>
   Dans les procédures appelées par la commande <code class="command">CALL</code> ainsi
   que dans les blocs de code anonymes (commande <code class="command">DO</code>), il
   est possible de terminer les transactions en utilisant les commandes
   <code class="command">COMMIT</code> et <code class="command">ROLLBACK</code>. Une nouvelle
   transaction est démarrée automatiquement après qu'une transaction ait été
   terminée en utilisant ces commandes, donc il n'existe pas de commande
   <code class="command">START TRANSACTION</code>. (Notez que <code class="command">BEGIN</code>
   et <code class="command">END</code> ont une signification différente dans PL/pgSQL.)
  </p><p>
   Voici un exemple simple :
   </p><pre class="programlisting">
CREATE PROCEDURE transaction_test1()
LANGUAGE plpgsql
AS $$
BEGIN
    FOR i IN 0..9 LOOP
        INSERT INTO test1 (a) VALUES (i);
        IF i % 2 = 0 THEN
            COMMIT;
        ELSE
            ROLLBACK;
        END IF;
    END LOOP;
END
$$;

CALL transaction_test1();
   </pre><p>
  </p><p>
   Le contrôle des transactions est seulement possible dans les appels à
   <code class="command">CALL</code> et <code class="command">DO</code> à partir du plus haut
   niveau ou dans les appels imbriqués à <code class="command">CALL</code> ou
   <code class="command">DO</code> sans autre commande. Par exemple, si la pile d'appel
   est <code class="command">CALL proc1()</code> → <code class="command">CALL proc2()</code>
   → <code class="command">CALL proc3()</code>, alors la deuxième et la troisième
   procédures peuvent exécuter les actions de contrôle de transaction. Mais
   si la pile d'appel est <code class="command">CALL proc1()</code> →
   <code class="command">SELECT func2()</code> → <code class="command">CALL proc3()</code>,
   alors la dernière procédure ne peut pas faire de contrôle de transactions
   à cause du <code class="command">SELECT</code>.
  </p><p>
   <span class="application">PL/pgSQL</span> n'accepte pas les commandes pour les
   savepoints (<code class="command">SAVEPOINT</code>/<code class="command">ROLLBACK TO
   SAVEPOINT</code>/<code class="command">RELEASE SAVEPOINT</code>). Les usages
   typiques des savepoints peuvent être remplacés par des blocs d'exception
   (voir <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-ERROR-TRAPPING" title="41.6.8. Récupérer les erreurs">Section 41.6.8</a>). Dans les faits, un bloc
   aves des gestionnaires d'exception forme une sous-transaction, ce qui signifie
   que les transactions ne peuvent pas être terminées à l'intérieur d'un tel
   bloc.
  </p><p>
   Des considérations spéciales s'appliquent aux boucles de curseur.
   Considérez cet exemple :
   </p><pre class="programlisting">
CREATE PROCEDURE transaction_test2()
LANGUAGE plpgsql
AS $$
DECLARE
    r RECORD;
BEGIN
    FOR r IN SELECT * FROM test2 ORDER BY x LOOP
        INSERT INTO test1 (a) VALUES (r.x);
        COMMIT;
    END LOOP;
END;
$$;

CALL transaction_test2();
   </pre><p>
   Habituellement, les curseurs sont automatiquement fermés au moment de la
   validation de la transaction. Néanmoins, un curseur créé dans une boucle
   comme celle-ci est automatiquement converti en un curseur maintenable par
   le premier <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code>. Ceci
   signifie que le curseur est complètement évalué au premier
   <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code> plutôt que ligne
   par ligne. Le curseur est toujours automatiquement supprimé après la
   boucle, donc c'est pratiquement invisible pour l'utilisateur. Mais il faut
   garder en tête que tout verrou de table ou de ligne pris par le curseur
   n'existera plus après le premier <code class="command">COMMIT</code> ou
   <code class="command">ROLLBACK</code>.
  </p><p>
   Les commandes de transaction ne sont pas autorisées dans les boucles de
   curseur exécutés par des commandes qui ne sont pas en lecture seule (par
   exemple <code class="command">UPDATE ... RETURNING</code>).
  </p></div>
