import csv
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from apps.elections.models import Election
from apps.constituencies.models import Constituency
from apps.parties.models import Party
from apps.candidates.models import Candidate
from apps.results.models import ElectionResult, ElectionConstituencySummary


class Command(BaseCommand):
    help = 'Import election data from a CSV file. CSV must contain required columns.'

    def add_arguments(self, parser):
        parser.add_argument('csvfile', type=str, help='Path to the CSV file to import')

    def handle(self, *args, **options):
        path = options['csvfile']
        try:
            with open(path, newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                self.stdout.write(self.style.NOTICE(f'Reading {path}'))
                created = 0
                updated = 0
                errors = []
                with transaction.atomic():
                    for row in reader:
                        try:
                            year = int(row.get('year') or row.get('election_year'))
                            election_name = row.get('election_name') or f'{year} Election'
                            election, _ = Election.objects.get_or_create(year=year, name=election_name)

                            constituency_number = int(row.get('constituency_number')) if row.get('constituency_number') else None
                            constituency_name = row.get('constituency') or row.get('constituency_name')
                            if constituency_number:
                                constituency, _ = Constituency.objects.get_or_create(constituency_number=constituency_number, defaults={'name': constituency_name or ''})
                            else:
                                constituency, _ = Constituency.objects.get_or_create(name=constituency_name or '')

                            party_name = row.get('party') or row.get('party_name') or 'Independent'
                            party_code = row.get('party_code') or party_name[:10]
                            party, _ = Party.objects.get_or_create(party_code=party_code, defaults={'name': party_name, 'abbreviation': row.get('abbreviation','')})

                            candidate_name = row.get('candidate') or row.get('candidate_name')
                            candidate, _ = Candidate.objects.get_or_create(name=candidate_name or 'Unknown', election=election, constituency=constituency, party=party)

                            votes = int(row.get('votes') or 0)
                            vote_share = row.get('vote_share')
                            vote_share = float(vote_share) if vote_share not in (None,'') else None

                            result, created_flag = ElectionResult.objects.update_or_create(
                                election=election,
                                constituency=constituency,
                                candidate=candidate,
                                defaults={'votes': votes, 'vote_share': vote_share}
                            )
                            if created_flag:
                                created += 1
                            else:
                                updated += 1
                        except Exception as e:
                            errors.append(str(e))
                self.stdout.write(self.style.SUCCESS(f'Import complete. Created: {created}, Updated: {updated}'))
                if errors:
                    self.stdout.write(self.style.ERROR(f'Errors: {len(errors)}'))
        except FileNotFoundError:
            raise CommandError(f'File not found: {path}')
