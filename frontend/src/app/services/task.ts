import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Task } from '../models/task.model';

@Injectable({
  providedIn: 'root'
})
export class TaskService {
  // URL del tuo backend Flask
  private apiUrl = 'http://127.0.0.1:5000/tasks';

  constructor(private http: HttpClient) { }

  // Visualizzare l'elenco dei task [cite: 5, 7]
  getTasks(): Observable<Task[]> {
    return this.http.get<Task[]>(this.apiUrl);
  }

  // Inserire nuovi task [cite: 5, 7]
  addTask(title: string): Observable<any> {
    return this.http.post(this.apiUrl, { title: title });
  }

  // Eliminare task esistenti [cite: 5, 7]
  deleteTask(id: number): Observable<any> {
    return this.http.delete(`${this.apiUrl}/${id}`);
  }
}