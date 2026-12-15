// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianDevicesRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>MTA</p>
     */
    @NameInMap("cursor")
    public String cursor;

    /**
     * <strong>example:</strong>
     * <p>10</p>
     */
    @NameInMap("pageSize")
    public Long pageSize;

    public static ListKanjianDevicesRequest build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianDevicesRequest self = new ListKanjianDevicesRequest();
        return TeaModel.build(map, self);
    }

    public ListKanjianDevicesRequest setCursor(String cursor) {
        this.cursor = cursor;
        return this;
    }
    public String getCursor() {
        return this.cursor;
    }

    public ListKanjianDevicesRequest setPageSize(Long pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Long getPageSize() {
        return this.pageSize;
    }

}
