// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianTasksResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListKanjianTasksResponseBody body;

    public static ListKanjianTasksResponse build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianTasksResponse self = new ListKanjianTasksResponse();
        return TeaModel.build(map, self);
    }

    public ListKanjianTasksResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListKanjianTasksResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListKanjianTasksResponse setBody(ListKanjianTasksResponseBody body) {
        this.body = body;
        return this;
    }
    public ListKanjianTasksResponseBody getBody() {
        return this.body;
    }

}
