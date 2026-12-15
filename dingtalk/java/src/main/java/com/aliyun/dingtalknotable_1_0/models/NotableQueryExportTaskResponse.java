// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalknotable_1_0.models;

import com.aliyun.tea.*;

public class NotableQueryExportTaskResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public NotableQueryExportTaskResponseBody body;

    public static NotableQueryExportTaskResponse build(java.util.Map<String, ?> map) throws Exception {
        NotableQueryExportTaskResponse self = new NotableQueryExportTaskResponse();
        return TeaModel.build(map, self);
    }

    public NotableQueryExportTaskResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public NotableQueryExportTaskResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public NotableQueryExportTaskResponse setBody(NotableQueryExportTaskResponseBody body) {
        this.body = body;
        return this;
    }
    public NotableQueryExportTaskResponseBody getBody() {
        return this.body;
    }

}
