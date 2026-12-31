<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models;

use AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountBarDataResponseBody\concurrentDataList;
use AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountBarDataResponseBody\countDataList;
use AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountBarDataResponseBody\durationDataList;
use AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountBarDataResponseBody\memberConcurrentDataList;
use AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountBarDataResponseBody\memberDurationDataList;
use AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountBarDataResponseBody\personDataList;
use AlibabaCloud\Tea\Model;

class GetAccountBarDataResponseBody extends Model
{
    /**
     * @var concurrentDataList[]
     */
    public $concurrentDataList;

    /**
     * @var countDataList[]
     */
    public $countDataList;

    /**
     * @var durationDataList[]
     */
    public $durationDataList;

    /**
     * @var memberConcurrentDataList[]
     */
    public $memberConcurrentDataList;

    /**
     * @var memberDurationDataList[]
     */
    public $memberDurationDataList;

    /**
     * @var personDataList[]
     */
    public $personDataList;
    protected $_name = [
        'concurrentDataList' => 'concurrentDataList',
        'countDataList' => 'countDataList',
        'durationDataList' => 'durationDataList',
        'memberConcurrentDataList' => 'memberConcurrentDataList',
        'memberDurationDataList' => 'memberDurationDataList',
        'personDataList' => 'personDataList',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->concurrentDataList) {
            $res['concurrentDataList'] = [];
            if (null !== $this->concurrentDataList && \is_array($this->concurrentDataList)) {
                $n = 0;
                foreach ($this->concurrentDataList as $item) {
                    $res['concurrentDataList'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->countDataList) {
            $res['countDataList'] = [];
            if (null !== $this->countDataList && \is_array($this->countDataList)) {
                $n = 0;
                foreach ($this->countDataList as $item) {
                    $res['countDataList'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->durationDataList) {
            $res['durationDataList'] = [];
            if (null !== $this->durationDataList && \is_array($this->durationDataList)) {
                $n = 0;
                foreach ($this->durationDataList as $item) {
                    $res['durationDataList'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->memberConcurrentDataList) {
            $res['memberConcurrentDataList'] = [];
            if (null !== $this->memberConcurrentDataList && \is_array($this->memberConcurrentDataList)) {
                $n = 0;
                foreach ($this->memberConcurrentDataList as $item) {
                    $res['memberConcurrentDataList'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->memberDurationDataList) {
            $res['memberDurationDataList'] = [];
            if (null !== $this->memberDurationDataList && \is_array($this->memberDurationDataList)) {
                $n = 0;
                foreach ($this->memberDurationDataList as $item) {
                    $res['memberDurationDataList'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->personDataList) {
            $res['personDataList'] = [];
            if (null !== $this->personDataList && \is_array($this->personDataList)) {
                $n = 0;
                foreach ($this->personDataList as $item) {
                    $res['personDataList'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return GetAccountBarDataResponseBody
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['concurrentDataList'])) {
            if (!empty($map['concurrentDataList'])) {
                $model->concurrentDataList = [];
                $n = 0;
                foreach ($map['concurrentDataList'] as $item) {
                    $model->concurrentDataList[$n++] = null !== $item ? concurrentDataList::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['countDataList'])) {
            if (!empty($map['countDataList'])) {
                $model->countDataList = [];
                $n = 0;
                foreach ($map['countDataList'] as $item) {
                    $model->countDataList[$n++] = null !== $item ? countDataList::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['durationDataList'])) {
            if (!empty($map['durationDataList'])) {
                $model->durationDataList = [];
                $n = 0;
                foreach ($map['durationDataList'] as $item) {
                    $model->durationDataList[$n++] = null !== $item ? durationDataList::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['memberConcurrentDataList'])) {
            if (!empty($map['memberConcurrentDataList'])) {
                $model->memberConcurrentDataList = [];
                $n = 0;
                foreach ($map['memberConcurrentDataList'] as $item) {
                    $model->memberConcurrentDataList[$n++] = null !== $item ? memberConcurrentDataList::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['memberDurationDataList'])) {
            if (!empty($map['memberDurationDataList'])) {
                $model->memberDurationDataList = [];
                $n = 0;
                foreach ($map['memberDurationDataList'] as $item) {
                    $model->memberDurationDataList[$n++] = null !== $item ? memberDurationDataList::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['personDataList'])) {
            if (!empty($map['personDataList'])) {
                $model->personDataList = [];
                $n = 0;
                foreach ($map['personDataList'] as $item) {
                    $model->personDataList[$n++] = null !== $item ? personDataList::fromMap($item) : $item;
                }
            }
        }

        return $model;
    }
}
