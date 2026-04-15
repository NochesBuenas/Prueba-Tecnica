import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClientModule, HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, HttpClientModule],
  templateUrl: './app.html',
  styleUrls: ['./app.css']
})
export class AppComponent implements OnInit {
  ciudades: any[] = [];

  constructor(private http: HttpClient, private cdr: ChangeDetectorRef) {}

  ngOnInit() {
    this.cargarClima();
    setInterval(() => {
      this.cargarClima();
    }, 30000);
  }

  cargarClima() {
    this.http.get<any[]>('http://127.0.0.1:8000/ciudades').subscribe({
      next: (data) => {
        this.ciudades = data;
        this.cdr.detectChanges();
      },
      error: (err) => console.error("Error:", err)
    });
  }
}