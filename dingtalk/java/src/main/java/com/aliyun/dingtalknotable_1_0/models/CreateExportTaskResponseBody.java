// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalknotable_1_0.models;

import com.aliyun.tea.*;

public class CreateExportTaskResponseBody extends TeaModel {
    @NameInMap("status")
    public String status;

    @NameInMap("taskId")
    public String taskId;

    public static CreateExportTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        CreateExportTaskResponseBody self = new CreateExportTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public CreateExportTaskResponseBody setStatus(String status) {
        this.status = status;
        return this;
    }
    public String getStatus() {
        return this.status;
    }

    public CreateExportTaskResponseBody setTaskId(String taskId) {
        this.taskId = taskId;
        return this;
    }
    public String getTaskId() {
        return this.taskId;
    }

}
