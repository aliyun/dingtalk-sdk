// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalknotable_1_0.models;

import com.aliyun.tea.*;

public class NotableQueryExportTaskResponseBody extends TeaModel {
    @NameInMap("downloadUrl")
    public String downloadUrl;

    @NameInMap("fileName")
    public String fileName;

    @NameInMap("status")
    public String status;

    @NameInMap("taskId")
    public String taskId;

    public static NotableQueryExportTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        NotableQueryExportTaskResponseBody self = new NotableQueryExportTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public NotableQueryExportTaskResponseBody setDownloadUrl(String downloadUrl) {
        this.downloadUrl = downloadUrl;
        return this;
    }
    public String getDownloadUrl() {
        return this.downloadUrl;
    }

    public NotableQueryExportTaskResponseBody setFileName(String fileName) {
        this.fileName = fileName;
        return this;
    }
    public String getFileName() {
        return this.fileName;
    }

    public NotableQueryExportTaskResponseBody setStatus(String status) {
        this.status = status;
        return this;
    }
    public String getStatus() {
        return this.status;
    }

    public NotableQueryExportTaskResponseBody setTaskId(String taskId) {
        this.taskId = taskId;
        return this;
    }
    public String getTaskId() {
        return this.taskId;
    }

}
