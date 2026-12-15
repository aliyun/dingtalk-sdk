// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalknotable_1_0.models;

import com.aliyun.tea.*;

public class QueryExportTaskResponseBody extends TeaModel {
    @NameInMap("downloadUrl")
    public String downloadUrl;

    @NameInMap("fileName")
    public String fileName;

    @NameInMap("status")
    public String status;

    @NameInMap("taskId")
    public String taskId;

    public static QueryExportTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryExportTaskResponseBody self = new QueryExportTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryExportTaskResponseBody setDownloadUrl(String downloadUrl) {
        this.downloadUrl = downloadUrl;
        return this;
    }
    public String getDownloadUrl() {
        return this.downloadUrl;
    }

    public QueryExportTaskResponseBody setFileName(String fileName) {
        this.fileName = fileName;
        return this;
    }
    public String getFileName() {
        return this.fileName;
    }

    public QueryExportTaskResponseBody setStatus(String status) {
        this.status = status;
        return this;
    }
    public String getStatus() {
        return this.status;
    }

    public QueryExportTaskResponseBody setTaskId(String taskId) {
        this.taskId = taskId;
        return this;
    }
    public String getTaskId() {
        return this.taskId;
    }

}
